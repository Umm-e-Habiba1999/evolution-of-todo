/**
 * Debug script to examine JWT tokens from the backend
 */

const API_BASE = 'http://localhost:8000';

async function loginAndExamineToken() {
    // First, create a user
    console.log('Creating test user...');
    const username = `debuguser_${Date.now()}`;
    const regResponse = await fetch(`${API_BASE}/api/auth/register`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            username: username,
            email: `debug${Date.now()}@example.com`,
            password: 'testpass123'
        })
    });

    if (regResponse.ok) {
        console.log('✅ User created');
    } else {
        console.log('❌ Failed to create user:', await regResponse.json());
        return;
    }

    // Login
    console.log('\nLogging in...');
    const loginResponse = await fetch(`${API_BASE}/api/auth/login`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            username_or_email: username,
            password: 'testpass123'
        })
    });

    if (!loginResponse.ok) {
        console.log('❌ Login failed:', await loginResponse.json());
        return;
    }

    const data = await loginResponse.json();
    console.log('✅ Login successful');
    console.log('\n📦 Token Data:');
    console.log(`   Access Token: ${data.access_token}`);
    console.log(`   Token Length: ${data.access_token.length}`);

    // Decode token
    const parts = data.access_token.split('.');
    console.log(`\n   Token Parts: ${parts.length}`);

    if (parts.length === 3) {
        // Header
        const header = JSON.parse(atob(parts[0]));
        console.log('\n   📋 Header:');
        console.log('   ', JSON.stringify(header, null, 2));

        // Payload
        const payload = JSON.parse(atob(parts[1]));
        console.log('\n   📋 Payload:');
        console.log('   ', JSON.stringify(payload, null, 2));

        // Check sub field specifically
        console.log('\n   🔍 Subject (sub) Analysis:');
        console.log(`   - Value: ${payload.sub}`);
        console.log(`   - Type: ${typeof payload.sub}`);
        console.log(`   - Is String: ${typeof payload.sub === 'string' ? '✅ YES' : '❌ NO'}`);

        // Verify with backend
        console.log('\n🧪 Testing token with backend /api/9/tasks endpoint...');
        const testResponse = await fetch(`${API_BASE}/api/9/tasks`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${data.access_token}`
            }
        });

        console.log(`   Status: ${testResponse.status}`);
        const errorData = await testResponse.json();
        console.log(`   Response: ${JSON.stringify(errorData, null, 2)}`);
    }
}

loginAndExamineToken().catch(console.error);
