#!/usr/bin/env python3
"""
Read Google Drive folder '611 Management Sheets' and analyze structure.
Uses Google Drive API credentials from admin-invoice-system .env file.
"""

import sys
import os
import json
from datetime import datetime
from pathlib import Path
import pickle

# Load .env file
env_file = r'C:\1337\Work_Tools\admin-invoice-system\.env'
if os.path.exists(env_file):
    with open(env_file, 'r') as f:
        for line in f:
            if line.strip() and not line.startswith('#'):
                key, value = line.strip().split('=', 1)
                os.environ[key] = value

from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request as TransportRequest
from googleapiclient.discovery import build

# OAuth scopes
SCOPES = ['https://www.googleapis.com/auth/drive.readonly']

def get_drive_service():
    """Authenticate and return Google Drive API service."""
    creds = None
    token_file = os.path.expanduser('~/.google_drive_token.pickle')

    # Try to load existing token
    if os.path.exists(token_file):
        with open(token_file, 'rb') as token:
            creds = pickle.load(token)
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(TransportRequest())
                return build('drive', 'v3', credentials=creds)
            if creds and creds.valid:
                return build('drive', 'v3', credentials=creds)

    # Create OAuth flow using credentials from .env
    client_id = os.getenv('GOOGLE_CLIENT_ID')
    client_secret = os.getenv('GOOGLE_CLIENT_SECRET')
    redirect_uri = os.getenv('GOOGLE_REDIRECT_URI', 'http://localhost:5000/api/google-drive/callback')

    if not client_id or not client_secret:
        print("ERROR: GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET not found")
        sys.exit(1)

    # Create credentials dict for flow
    client_config = {
        'installed': {
            'client_id': client_id,
            'client_secret': client_secret,
            'auth_uri': 'https://accounts.google.com/o/oauth2/auth',
            'token_uri': 'https://oauth2.googleapis.com/token',
            'redirect_uris': [redirect_uri],
        }
    }

    # Create flow from config
    flow = InstalledAppFlow.from_client_config(client_config, SCOPES)
    creds = flow.run_local_server(port=8080)

    # Save token for next time
    with open(token_file, 'wb') as token:
        pickle.dump(creds, token)

    return build('drive', 'v3', credentials=creds)

def find_folder_by_name(service, folder_name, parent_id=None):
    """Find folder ID by name."""
    query = f"name='{folder_name}' and mimeType='application/vnd.google-apps.folder' and trashed=false"
    if parent_id:
        query += f" and '{parent_id}' in parents"

    results = service.files().list(
        q=query,
        spaces='drive',
        pageSize=1,
        fields='files(id, name, modifiedTime, webViewLink)'
    ).execute()

    files = results.get('files', [])
    if files:
        return files[0]
    return None

def list_folder_contents(service, folder_id, path_prefix=""):
    """Recursively list all contents of a folder."""
    items = {
        'folders': [],
        'files': [],
        'total_items': 0
    }

    try:
        query = f"'{folder_id}' in parents and trashed=false"
        results = service.files().list(
            q=query,
            spaces='drive',
            pageSize=1000,
            fields='files(id, name, mimeType, size, modifiedTime, webViewLink, description)'
        ).execute()

        files = results.get('files', [])

        for file in files:
            item = {
                'name': file.get('name'),
                'id': file.get('id'),
                'modified': file.get('modifiedTime', 'N/A'),
                'size': file.get('size', 'N/A'),
                'webViewLink': file.get('webViewLink'),
                'description': file.get('description', '')
            }

            if file['mimeType'] == 'application/vnd.google-apps.folder':
                # Recursively get subfolder contents
                subfolder_path = f"{path_prefix}/{file['name']}"
                subfolder_contents = list_folder_contents(service, file['id'], subfolder_path)
                item['path'] = subfolder_path
                item['type'] = 'folder'
                item['contents'] = subfolder_contents
                items['folders'].append(item)
                items['total_items'] += 1 + subfolder_contents['total_items']
            else:
                # It's a file
                item['path'] = f"{path_prefix}/{file['name']}"
                item['type'] = 'file'
                # Determine file type
                mime = file['mimeType']
                if 'spreadsheet' in mime:
                    item['file_type'] = 'Google Sheet'
                elif 'document' in mime:
                    item['file_type'] = 'Google Doc'
                elif 'presentation' in mime:
                    item['file_type'] = 'Google Slides'
                else:
                    item['file_type'] = mime.split('/')[-1].upper()

                items['files'].append(item)
                items['total_items'] += 1

    except Exception as e:
        print(f"Error listing {folder_id}: {e}")

    return items

def analyze_structure(items):
    """Analyze folder structure for patterns."""
    patterns = {
        'organizational_motifs': [],
        'naming_conventions': [],
        'file_types': {},
        'thematic_groupings': [],
        'folder_organization': 'Unknown'
    }

    # Count file types
    def count_types(item_list):
        for item in item_list:
            if item['type'] == 'file':
                ftype = item.get('file_type', 'Unknown')
                patterns['file_types'][ftype] = patterns['file_types'].get(ftype, 0) + 1
            elif item['type'] == 'folder':
                if 'contents' in item:
                    count_types(item['contents'].get('files', []))
                    for subfolder in item['contents'].get('folders', []):
                        count_types([subfolder])

    count_types(items['files'] + items['folders'])

    # Analyze naming patterns in folders
    folder_names = [f['name'] for f in items['folders']]
    if folder_names:
        if all(name[0].isdigit() for name in folder_names if name):
            patterns['naming_conventions'].append('Numerically indexed folders')
        if any('-' in name for name in folder_names):
            patterns['naming_conventions'].append('Hyphenated names')
        if any('_' in name for name in folder_names):
            patterns['naming_conventions'].append('Underscore separated names')

    return patterns

def main():
    print("Reading Google Drive folder '611 Management Sheets'...")
    print()

    try:
        service = get_drive_service()
        print("[OK] Authenticated with Google Drive API")

        # Find the folder
        folder_info = find_folder_by_name(service, '611 Management Sheets')
        if not folder_info:
            print("ERROR: Could not find folder '611 Management Sheets'")
            sys.exit(1)

        print(f"[OK] Found folder: {folder_info['name']}")
        print(f"     Folder ID: {folder_info['id']}")
        print()

        # List contents recursively
        print("Scanning folder contents...")
        contents = list_folder_contents(service, folder_info['id'])

        print(f"[OK] Found {len(contents['folders'])} subfolders")
        print(f"[OK] Found {len(contents['files'])} top-level files")
        print(f"[OK] Total items: {contents['total_items']}")
        print()

        # Analyze patterns
        patterns = analyze_structure(contents)

        # Build output structure
        output = {
            'folder': folder_info,
            'structure': contents,
            'analysis': {
                'total_folders': len(contents['folders']),
                'total_files': len(contents['files']),
                'total_items': contents['total_items'],
                'file_types': patterns['file_types'],
                'patterns': patterns
            },
            'scan_timestamp': datetime.now().isoformat()
        }

        # Save to JSON
        output_file = Path('C:\\1337\\611_sheets_structure.json')
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2, default=str)

        print(f"[OK] Saved detailed structure to: {output_file}")
        print()
        print("File types found:")
        for ftype, count in sorted(patterns['file_types'].items(), key=lambda x: x[1], reverse=True):
            print(f"  - {ftype}: {count}")

        # Print folder structure
        print()
        print("Folder structure:")
        for folder in contents['folders']:
            print(f"  [FOLDER] {folder['name']}")
            if folder.get('contents', {}).get('folders'):
                for subfolder in folder['contents']['folders']:
                    print(f"     [FOLDER] {subfolder['name']}")
            if folder.get('contents', {}).get('files'):
                for file in folder['contents']['files'][:5]:  # Show first 5
                    print(f"     [FILE] {file['name']} ({file.get('file_type', 'Unknown')})")
                extra = len(folder['contents']['files']) - 5
                if extra > 0:
                    print(f"     ... and {extra} more files")

        return output

    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    data = main()
