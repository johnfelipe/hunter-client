"""Example usage of Hunter.io API client."""

import os
from hunter_client import HunterClient, HunterAPIError


def main() -> None:
    """Demonstrate Hunter.io API client usage."""
    # Get API key from environment variable
    api_key = os.getenv('HUNTER_API_KEY', 'your_api_key_here')
    
    # Initialize the client
    with HunterClient(api_key=api_key) as client:
        print('Hunter.io API Client Example\n')
        print('=' * 50)
        
        # Example 1: Domain Search
        print('\n1. Domain Search Example:')
        print('-' * 30)
        try:
            domain_result = client.domain_search(
                domain='stripe.com',
                limit=3,
                type_filter='personal',
            )
            
            print(f'Domain: {domain_result.domain}')
            print(f'Organization: {domain_result.organization}')
            print(f'Found {len(domain_result.emails)} email(s):')
            
            for email in domain_result.emails:
                print(f'  - {email.value}')
                if email.first_name and email.last_name:
                    print(f'    Name: {email.first_name} {email.last_name}')
                if email.position:
                    print(f'    Position: {email.position}')
                if email.confidence:
                    print(f'    Confidence: {email.confidence}%')
        except HunterAPIError as e:
            print(f'Error: {e}')
        
        # Example 2: Email Finder
        print('\n2. Email Finder Example:')
        print('-' * 30)
        try:
            person_email = client.email_finder(
                domain='github.com',
                first_name='Nat',
                last_name='Friedman',
            )
            
            if person_email.email:
                print(f'Found email: {person_email.email}')
                print(f'Confidence score: {person_email.score}%')
                if person_email.position:
                    print(f'Position: {person_email.position}')
            else:
                print('No email found for this person')
        except HunterAPIError as e:
            print(f'Error: {e}')
        
        # Example 3: Email Verifier
        print('\n3. Email Verifier Example:')
        print('-' * 30)
        try:
            verification = client.email_verifier('test@example.com')
            
            print(f'Email: {verification.email}')
            print(f'Result: {verification.result}')
            if verification.score:
                print(f'Score: {verification.score}%')
            
            # Check various validation attributes
            validation_checks = {
                'Format valid': verification.regexp,
                'Not gibberish': not verification.gibberish if verification.gibberish is not None else None,
                'Not disposable': not verification.disposable if verification.disposable is not None else None,
                'Has MX records': verification.mx_records,
                'SMTP check passed': verification.smtp_check,
            }
            
            print('\nValidation checks:')
            for check, passed in validation_checks.items():
                if passed is not None:
                    status = '✓' if passed else '✗'
                    print(f'  {status} {check}')
        except HunterAPIError as e:
            print(f'Error: {e}')


if __name__ == '__main__':
    main()
