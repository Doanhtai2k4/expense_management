"""
VietQR API Integration
Tra cứu tên chủ tài khoản từ số tài khoản và mã ngân hàng
"""

import requests
import os
from typing import Optional, Dict

# VietQR.io API Configuration
VIETQR_API_URL = "https://api.vietqr.io/v2/lookup"

# Lấy từ environment variables hoặc để trống (sẽ hướng dẫn user đăng ký)
VIETQR_CLIENT_ID = os.environ.get('VIETQR_CLIENT_ID', '')
VIETQR_API_KEY = os.environ.get('VIETQR_API_KEY', '')


def get_bank_bin_mapping():
    """Mapping Bank Code -> Bank BIN cho VietQR API"""
    return {
        # Major banks
        'Vietcombank': '970436',
        'VCB': '970436',
        'Techcombank': '970407',
        'TCB': '970407',
        'BIDV': '970418',
        'Vietinbank': '970415',
        'VTB': '970415',
        'Agribank': '970405',
        'ACB': '970416',
        'MBBank': '970422',
        'MB': '970422',
        'VPBank': '970432',
        'VPB': '970432',
        'Sacombank': '970403',
        'STB': '970403',
        'HDBank': '970437',
        'VIB': '970441',
        'SHB': '970443',
        'TPBank': '970423',
        'MSB': '970426',
        'OCB': '970448',
        'SCB': '970429',
        'SeABank': '970440',
        'BAB': '970409',
        'LienVietPostBank': '970449',
        'LPBK': '970449',
        'KienlongBank': '970452',
        'DongABank': '970406',
        'NamABank': '970428',
        'PVcomBank': '970412',
        'BacABank': '970409',
        'GPBank': '970408',
        'VietABank': '970427',
        'VietCapitalBank': '970454',
        'ABBank': '970425',
        'VietBank': '970433',
        'NCB': '970419',
        'OCB': '970448',
        'PGBank': '970430',
        'Timo': '963388',
        'CAKE': '546034',
        'Ubank': '546035',
    }


def lookup_account_name(bank_code: str, account_number: str) -> Optional[Dict]:
    """
    Tra cứu tên chủ tài khoản qua VietQR API
    
    Args:
        bank_code: Mã ngân hàng (VD: 'VCB', 'Techcombank', hoặc BIN '970407')
        account_number: Số tài khoản
        
    Returns:
        Dict chứa thông tin tài khoản hoặc None nếu lỗi
        {
            'success': True/False,
            'accountName': 'NGUYEN VAN A',
            'bankName': 'Techcombank',
            'accountNumber': '123456789',
            'error': 'Error message if any'
        }
    """
    
    # Kiểm tra API credentials
    if not VIETQR_CLIENT_ID or not VIETQR_API_KEY:
        return {
            'success': False,
            'error': 'VietQR API chưa được cấu hình. Vui lòng đăng ký tại vietqr.io để lấy API key miễn phí.'
        }
    
    # Convert bank code to BIN if needed
    bank_bin_map = get_bank_bin_mapping()
    
    if bank_code in bank_bin_map:
        bin_code = bank_bin_map[bank_code]
    elif bank_code.startswith('97') or bank_code.startswith('54') or bank_code.startswith('96'):
        # Đã là BIN code rồi
        bin_code = bank_code
    else:
        return {
            'success': False,
            'error': f'Không tìm thấy mã BIN cho ngân hàng: {bank_code}'
        }
    
    try:
        # Prepare request
        headers = {
            'x-client-id': VIETQR_CLIENT_ID,
            'x-api-key': VIETQR_API_KEY,
            'Content-Type': 'application/json'
        }
        
        payload = {
            'bin': bin_code,
            'accountNumber': account_number
        }
        
        print(f"🔍 Calling VietQR API: {bin_code} - {account_number}")
        
        # Call API
        response = requests.post(
            VIETQR_API_URL,
            json=payload,
            headers=headers,
            timeout=10
        )
        
        # Parse response
        if response.status_code == 200:
            data = response.json()
            
            if data.get('code') == '00':
                # Success
                account_data = data.get('data', {})
                return {
                    'success': True,
                    'accountName': account_data.get('accountName', 'N/A'),
                    'bankName': account_data.get('bankName', bank_code),
                    'accountNumber': account_number
                }
            else:
                return {
                    'success': False,
                    'error': data.get('desc', 'Không tìm thấy thông tin tài khoản')
                }
        else:
            return {
                'success': False,
                'error': f'API Error: {response.status_code} - {response.text}'
            }
            
    except requests.exceptions.Timeout:
        return {
            'success': False,
            'error': 'Timeout khi gọi API VietQR. Vui lòng thử lại.'
        }
    except Exception as e:
        return {
            'success': False,
            'error': f'Lỗi khi tra cứu: {str(e)}'
        }


def demo_lookup():
    """Demo function để test API"""
    # Test với tài khoản demo (nếu có)
    result = lookup_account_name('Techcombank', '19075202346015')
    print("Demo Result:", result)
    return result


if __name__ == '__main__':
    # Test
    print("🧪 Testing VietQR API...")
    demo_lookup()
