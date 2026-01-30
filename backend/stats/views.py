from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import requests
import os
from .serializers import (
    StatisticsOverviewSerializer,
    TenderLifecycleSerializer,
    DepartmentSerializer,
    AuthoritySerializer,
    CategoryDistributionSerializer,
    TenderValueSerializer
)

# Tender247 API Configuration
TENDER247_API_URL = "https://partnersdataapi.tender247.com/T247Data/demo/api/tender-data"
TENDER247_API_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo2OTUwMTUsImNvbXBhbnlfbmFtZSI6IkRlbW8gUHJvZmlsZSIsInZhbGlkX3VwdG8iOiIyMDI3LTEyLTMwVDE4OjMwOjAwLjAwMFoiLCJjb21wYW55X3NlcnZpY2VfaWQiOjEsInVzZXJfZW1haWxfc2VydmljZV9xdWVyeV9pZCI6NzI1MzksImlhdCI6MTc2OTYwMzU0MSwiZXhwIjoxODMwMTkxMzk5fQ.3DYMkI-o-CwF8A-QK-W1E8QZjW5Ynfgou_ZuuQtl3vI"

def fetch_tender_data():
    """Fetch data from Tender247 API"""
    headers = {
        'Authorization': f'Bearer {TENDER247_API_TOKEN}',
        'Content-Type': 'application/json'
    }
    
    try:
        print("Attempting to fetch data from Tender247 API...")
        response = requests.get(TENDER247_API_URL, headers=headers, timeout=30)
        print(f"API Response Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"API Data Keys: {list(data.keys()) if isinstance(data, dict) else 'Not a dict'}")
            return data
        else:
            print(f"API Error Response: {response.text}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"API Request Exception: {e}")
        return None
    except Exception as e:
        print(f"Unexpected API Error: {e}")
        return None


def fetch_raw_tender_data():
    """Fetch raw data from Tender247 API without transformation"""
    headers = {
        'Authorization': f'Bearer {TENDER247_API_TOKEN}',
        'Content-Type': 'application/json'
    }
    
    try:
        print("Attempting to fetch RAW data from Tender247 API...")
        response = requests.get(TENDER247_API_URL, headers=headers, timeout=30)
        print(f"API Response Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"API Response Keys: {list(data.keys()) if isinstance(data, dict) else 'Not a dict'}")
            print(f"Number of records: {data.get('TotalRecord', 'Unknown')}")
            return data
        else:
            print(f"API Error Response: {response.text}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"API Request Exception: {e}")
        return None
    except Exception as e:
        print(f"Unexpected API Error: {e}")
        return None


@api_view(['GET'])
def get_raw_tender_data(request):
    """Return raw Tender247 API response without any transformation"""
    raw_data = fetch_raw_tender_data()
    if raw_data:
        return Response(raw_data)
    else:
        return Response({
            'error': 'Failed to fetch data from Tender247 API',
            'message': 'Please check your connection and API credentials'
        }, status=500)

# Sample statistics data (fallback if API fails)
STATISTICS_DATA = {
    'overview': {
        'activeTenders': 1247,
        'closingSoon': 186,
        'highValueTenders': 89,
        'totalEstimatedValue': '₹4,832 Cr'
    },
    'tenderLifecycle': {
        'published': 1247,
        'corrigendumIssued': 289,
        'bidSubmission': 856,
        'technicalEvaluation': 432,
        'financialEvaluation': 287,
        'awarded': 654,
        'cancelled': 123
    },
    'departments': [
        {'name': 'PWD', 'tenderCount': 327, 'color': '#3498db'},
        {'name': 'Health', 'tenderCount': 289, 'color': '#27ae60'},
        {'name': 'Education', 'tenderCount': 245, 'color': '#f39c12'},
        {'name': 'Urban Dev', 'tenderCount': 198, 'color': '#9b59b6'},
        {'name': 'Agriculture', 'tenderCount': 167, 'color': '#1abc9c'},
        {'name': 'Transport', 'tenderCount': 156, 'color': '#e74c3c'},
        {'name': 'Energy', 'tenderCount': 142, 'color': '#f1c40f'},
        {'name': 'Defense', 'tenderCount': 128, 'color': '#2980b9'},
        {'name': 'IT', 'tenderCount': 115, 'color': '#d35400'},
        {'name': 'Tourism', 'tenderCount': 98, 'color': '#95a5a6'}
    ],
    'topAuthorities': [
        {'authority': 'Ministry of Road Transport & Highways', 'tenderCount': 127, 'totalValue': '₹892 Cr', 'avgValue': '₹7.02 Cr'},
        {'authority': 'Indian Railways', 'tenderCount': 98, 'totalValue': '₹743 Cr', 'avgValue': '₹7.58 Cr'},
        {'authority': 'Central Public Works Department', 'tenderCount': 86, 'totalValue': '₹521 Cr', 'avgValue': '₹6.06 Cr'},
        {'authority': 'State Water Resources Dept.', 'tenderCount': 72, 'totalValue': '₹467 Cr', 'avgValue': '₹6.49 Cr'},
        {'authority': 'Municipal Corporation of Delhi', 'tenderCount': 65, 'totalValue': '₹389 Cr', 'avgValue': '₹5.98 Cr'}
    ],
    'categoryDistribution': [
        {'category': 'Infrastructure', 'percentage': 32, 'color': '#3498db'},
        {'category': 'Healthcare', 'percentage': 18, 'color': '#27ae60'},
        {'category': 'Education', 'percentage': 15, 'color': '#f39c12'},
        {'category': 'IT Services', 'percentage': 12, 'color': '#9b59b6'},
        {'category': 'Agriculture', 'percentage': 9, 'color': '#1abc9c'},
        {'category': 'Defense', 'percentage': 7, 'color': '#e74c3c'},
        {'category': 'Transport', 'percentage': 5, 'color': '#f1c40f'},
        {'category': 'Others', 'percentage': 2, 'color': '#95a5a6'}
    ],
    'tenderValues': [
        {'department': 'Road Transport', 'value': 892, 'color': '#3498db'},
        {'department': 'Railways', 'value': 743, 'color': '#27ae60'},
        {'department': 'CPWD', 'value': 521, 'color': '#f39c12'},
        {'department': 'Water Resources', 'value': 467, 'color': '#9b59b6'},
        {'department': 'Municipal Corp', 'value': 389, 'color': '#1abc9c'},
        {'department': 'Health Dept', 'value': 342, 'color': '#e74c3c'},
        {'department': 'Education', 'value': 287, 'color': '#f1c40f'},
        {'department': 'Energy', 'value': 245, 'color': '#2980b9'},
        {'department': 'Defense', 'value': 198, 'color': '#d35400'},
        {'department': 'IT', 'value': 156, 'color': '#95a5a6'}
    ]
}

@api_view(['GET'])
def health_check(request):
    """Health check endpoint"""
    return Response({'message': 'Server is running!', 'status': 'OK'})

@api_view(['GET'])
def get_all_statistics(request):
    """Get all statistics data"""
    # Try to fetch live data from Tender247 API
    api_data = fetch_tender_data()
    
    if api_data:
        # Transform API data to match our structure
        # This is a placeholder - you'll need to map the actual API response structure
        transformed_data = transform_api_data(api_data)
        return Response(transformed_data)
    else:
        # Fallback to sample data
        return Response(STATISTICS_DATA)

@api_view(['GET'])
def get_overview(request):
    """Get overview statistics"""
    api_data = fetch_tender_data()
    
    if api_data:
        transformed_data = transform_api_data(api_data)
        serializer = StatisticsOverviewSerializer(transformed_data['overview'])
    else:
        serializer = StatisticsOverviewSerializer(STATISTICS_DATA['overview'])
    
    return Response(serializer.data)

@api_view(['GET'])
def get_lifecycle(request):
    """Get tender lifecycle data"""
    api_data = fetch_tender_data()
    
    if api_data:
        transformed_data = transform_api_data(api_data)
        serializer = TenderLifecycleSerializer(transformed_data['tenderLifecycle'])
    else:
        serializer = TenderLifecycleSerializer(STATISTICS_DATA['tenderLifecycle'])
    
    return Response(serializer.data)

@api_view(['GET'])
def get_departments(request):
    """Get departments statistics"""
    api_data = fetch_tender_data()
    
    if api_data:
        transformed_data = transform_api_data(api_data)
        serializer = DepartmentSerializer(transformed_data['departments'], many=True)
    else:
        serializer = DepartmentSerializer(STATISTICS_DATA['departments'], many=True)
    
    return Response(serializer.data)

@api_view(['GET'])
def get_authorities(request):
    """Get top authorities data"""
    api_data = fetch_tender_data()
    
    if api_data:
        transformed_data = transform_api_data(api_data)
        serializer = AuthoritySerializer(transformed_data['topAuthorities'], many=True)
    else:
        serializer = AuthoritySerializer(STATISTICS_DATA['topAuthorities'], many=True)
    
    return Response(serializer.data)

@api_view(['GET'])
def get_categories(request):
    """Get category distribution"""
    api_data = fetch_tender_data()
    
    if api_data:
        transformed_data = transform_api_data(api_data)
        serializer = CategoryDistributionSerializer(transformed_data['categoryDistribution'], many=True)
    else:
        serializer = CategoryDistributionSerializer(STATISTICS_DATA['categoryDistribution'], many=True)
    
    return Response(serializer.data)

@api_view(['GET'])
def get_values(request):
    """Get tender values by department"""
    api_data = fetch_tender_data()
    
    if api_data:
        transformed_data = transform_api_data(api_data)
        serializer = TenderValueSerializer(transformed_data['tenderValues'], many=True)
    else:
        serializer = TenderValueSerializer(STATISTICS_DATA['tenderValues'], many=True)
    
    return Response(serializer.data)

def transform_api_data(api_data):
    """
    Transform Tender247 API data to match our statistics structure
    """
    # Extract the actual tender data from the API response
    tender_data = api_data.get('Data', [])
    
    print(f"Processing {len(tender_data)} tender records")
    
    # Calculate statistics from the tender data
    active_tenders = len(tender_data)
    closing_soon = sum(1 for tender in tender_data if is_closing_soon(tender))
    high_value_tenders = sum(1 for tender in tender_data if is_high_value(tender))
    total_value = sum(tender.get('value', 0) for tender in tender_data)
    
    # Group by departments/categories (simplified)
    departments = {}
    categories = {}
    
    for tender in tender_data:
        # Extract department info (simplified)
        dept = get_department_from_tender(tender)
        if dept in departments:
            departments[dept] += 1
        else:
            departments[dept] = 1
            
        # Extract category info
        category = get_category_from_tender(tender)
        if category in categories:
            categories[category] += 1
        else:
            categories[category] = 1
    
    # Convert to our format
    department_list = [{'name': dept, 'tenderCount': count, 'color': get_color_for_dept(dept)} 
                      for dept, count in list(departments.items())[:10]]  # Top 10
    
    category_list = [{'category': cat, 'percentage': int((count/len(tender_data))*100), 'color': get_color_for_category(cat)} 
                    for cat, count in list(categories.items())[:8]]  # Top 8
    
    return {
        'overview': {
            'activeTenders': active_tenders,
            'closingSoon': closing_soon,
            'highValueTenders': high_value_tenders,
            'totalEstimatedValue': f'₹{total_value/10000000:.2f} Cr' if total_value > 0 else '₹0 Cr'
        },
        'tenderLifecycle': {
            'published': active_tenders,
            'corrigendumIssued': 0,  # Not available in current API
            'bidSubmission': active_tenders,
            'technicalEvaluation': 0,
            'financialEvaluation': 0,
            'awarded': 0,
            'cancelled': 0
        },
        'departments': department_list,
        'topAuthorities': [],  # Not directly available
        'categoryDistribution': category_list,
        'tenderValues': [{'department': dept['name'], 'value': dept['tenderCount'] * 100, 'color': dept['color']} 
                        for dept in department_list[:10]]
    }

def is_closing_soon(tender):
    """Check if tender is closing soon (simplified)"""
    return False  # Implement proper logic based on biddeadline

def is_high_value(tender):
    """Check if tender is high value"""
    value = tender.get('value', 0)
    return value > 1000000  # 10 lakhs

def get_department_from_tender(tender):
    """Extract department from tender data"""
    # This is a simplified approach - you'd need to parse the tender description
    tender_id = str(tender.get('tenderid', ''))
    if 'PWD' in tender_id or 'PublicWorks' in tender_id:
        return 'PWD'
    elif 'Health' in tender_id:
        return 'Health'
    elif 'Education' in tender_id:
        return 'Education'
    else:
        return 'General'

def get_category_from_tender(tender):
    """Extract category from tender data"""
    # Simplified category extraction
    return 'Infrastructure'

def get_color_for_dept(dept):
    """Get color for department"""
    colors = ['#3498db', '#27ae60', '#f39c12', '#9b59b6', '#1abc9c', 
              '#e74c3c', '#f1c40f', '#2980b9', '#d35400', '#95a5a6']
    dept_colors = {dept: colors[i % len(colors)] for i, dept in enumerate(['PWD', 'Health', 'Education', 'General'])}
    return dept_colors.get(dept, '#34495e')

def get_color_for_category(cat):
    """Get color for category"""
    return '#3498db'  