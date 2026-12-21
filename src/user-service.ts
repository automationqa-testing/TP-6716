// Intentionally logs PII — semgrep-pii should detect and report these

export function processUser(email: string, phoneNumber: string): void {
  console.log(`Processing user: ${email}`);
  console.log('Phone on file: ' + phoneNumber);
}

export function logLogin(userEmail: string): void {
  console.log(`Login attempt: ${userEmail}`);
}
