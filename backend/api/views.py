from rest_framework import viewsets, status
from rest_framework.decorators import api_view, action, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.db.models import Avg, Count
import pandas as pd
import io
from .models import Dataset, Equipment
from .serializers import (
    DatasetSerializer, DatasetListSerializer, EquipmentSerializer,
    FileUploadSerializer, UserSerializer
)
from .utils import generate_pdf_report


@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """Register a new user"""
    username = request.data.get('username')
    password = request.data.get('password')
    email = request.data.get('email', '')
    
    if not username or not password:
        return Response(
            {'error': 'Username and password are required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    if User.objects.filter(username=username).exists():
        return Response(
            {'error': 'Username already exists'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    user = User.objects.create_user(username=username, password=password, email=email)
    token, created = Token.objects.get_or_create(user=user)
    
    return Response({
        'user': UserSerializer(user).data,
        'token': token.key
    }, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    """Login user and return token"""
    username = request.data.get('username')
    password = request.data.get('password')
    
    user = authenticate(username=username, password=password)
    
    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'user': UserSerializer(user).data,
            'token': token.key
        })
    else:
        return Response(
            {'error': 'Invalid credentials'},
            status=status.HTTP_401_UNAUTHORIZED
        )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request):
    """Logout user by deleting token"""
    try:
        request.user.auth_token.delete()
        return Response({'message': 'Successfully logged out'})
    except Exception as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_400_BAD_REQUEST
        )


class DatasetViewSet(viewsets.ModelViewSet):
    """ViewSet for Dataset operations"""
    queryset = Dataset.objects.all()
    serializer_class = DatasetSerializer
    permission_classes = [AllowAny]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return DatasetListSerializer
        return DatasetSerializer
    
    def list(self, request):
        """List all datasets (last 5)"""
        datasets = Dataset.objects.all()[:5]
        serializer = self.get_serializer(datasets, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk=None):
        """Get a single dataset with all equipment data"""
        try:
            dataset = Dataset.objects.get(pk=pk)
            serializer = self.get_serializer(dataset)
            return Response(serializer.data)
        except Dataset.DoesNotExist:
            return Response(
                {'error': 'Dataset not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['get'])
    def summary(self, request, pk=None):
        """Get summary statistics for a dataset"""
        try:
            dataset = Dataset.objects.get(pk=pk)
            equipments = dataset.equipments.all()
            
            # Calculate statistics
            stats = equipments.aggregate(
                avg_flowrate=Avg('flowrate'),
                avg_pressure=Avg('pressure'),
                avg_temperature=Avg('temperature')
            )
            
            # Count by type
            type_distribution = list(
                equipments.values('equipment_type')
                .annotate(count=Count('id'))
                .order_by('-count')
            )
            
            summary = {
                'total_count': equipments.count(),
                'average_flowrate': round(stats['avg_flowrate'], 2) if stats['avg_flowrate'] else 0,
                'average_pressure': round(stats['avg_pressure'], 2) if stats['avg_pressure'] else 0,
                'average_temperature': round(stats['avg_temperature'], 2) if stats['avg_temperature'] else 0,
                'type_distribution': type_distribution,
                'dataset_name': dataset.name,
                'uploaded_at': dataset.uploaded_at
            }
            
            return Response(summary)
        except Dataset.DoesNotExist:
            return Response(
                {'error': 'Dataset not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['get'])
    def download_pdf(self, request, pk=None):
        """Generate and download PDF report for a dataset"""
        try:
            dataset = Dataset.objects.get(pk=pk)
            pdf_buffer = generate_pdf_report(dataset)
            
            response = HttpResponse(pdf_buffer.getvalue(), content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="{dataset.name}_report.pdf"'
            return response
        except Dataset.DoesNotExist:
            return Response(
                {'error': 'Dataset not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                {'error': f'Error generating PDF: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


@api_view(['POST'])
@permission_classes([AllowAny])
def upload_csv(request):
    """Upload and process CSV file"""
    serializer = FileUploadSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    file = serializer.validated_data['file']
    name = serializer.validated_data.get('name', file.name)
    
    try:
        # Read CSV file
        if file.name.endswith('.csv'):
            df = pd.read_csv(file)
        elif file.name.endswith(('.xls', '.xlsx')):
            df = pd.read_excel(file)
        else:
            return Response(
                {'error': 'File must be CSV or Excel format'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Validate required columns
        required_columns = ['Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            return Response(
                {'error': f'Missing required columns: {", ".join(missing_columns)}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create dataset
        user = request.user if request.user.is_authenticated else None
        dataset = Dataset.objects.create(
            name=name,
            uploaded_by=user,
            file_path=file,
            total_records=len(df)
        )
        
        # Create equipment records
        equipments = []
        for _, row in df.iterrows():
            equipment = Equipment(
                dataset=dataset,
                equipment_name=str(row['Equipment Name']),
                equipment_type=str(row['Type']),
                flowrate=float(row['Flowrate']),
                pressure=float(row['Pressure']),
                temperature=float(row['Temperature'])
            )
            equipments.append(equipment)
        
        Equipment.objects.bulk_create(equipments)
        
        # Calculate and store summary
        stats = {
            'avg_flowrate': float(df['Flowrate'].mean()),
            'avg_pressure': float(df['Pressure'].mean()),
            'avg_temperature': float(df['Temperature'].mean()),
            'type_distribution': df['Type'].value_counts().to_dict()
        }
        dataset.summary_data = stats
        dataset.save()
        
        # Keep only last 5 datasets
        Dataset.keep_last_five()
        
        # Return dataset with summary
        serializer = DatasetSerializer(dataset)
        return Response({
            'message': 'File uploaded successfully',
            'dataset': serializer.data
        }, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        return Response(
            {'error': f'Error processing file: {str(e)}'},
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET'])
@permission_classes([AllowAny])
def get_statistics(request):
    """Get overall statistics across all datasets"""
    try:
        total_datasets = Dataset.objects.count()
        total_equipments = Equipment.objects.count()
        
        if total_equipments == 0:
            return Response({
                'total_datasets': 0,
                'total_equipments': 0,
                'message': 'No data available'
            })
        
        stats = Equipment.objects.aggregate(
            avg_flowrate=Avg('flowrate'),
            avg_pressure=Avg('pressure'),
            avg_temperature=Avg('temperature')
        )
        
        type_distribution = list(
            Equipment.objects.values('equipment_type')
            .annotate(count=Count('id'))
            .order_by('-count')
        )
        
        return Response({
            'total_datasets': total_datasets,
            'total_equipments': total_equipments,
            'average_flowrate': round(stats['avg_flowrate'], 2),
            'average_pressure': round(stats['avg_pressure'], 2),
            'average_temperature': round(stats['avg_temperature'], 2),
            'type_distribution': type_distribution
        })
    except Exception as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
