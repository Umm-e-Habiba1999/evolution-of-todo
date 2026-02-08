'use client'

import { useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'
import Link from 'next/link'
import { FiUser, FiMail, FiLock, FiEye, FiEyeOff, FiLoader } from 'react-icons/fi'
import apiClient from '../../lib/api-client'

export default function LoginPage() {
  const [isLogin, setIsLogin] = useState(true)
  const [showPassword, setShowPassword] = useState(false)
  const [formData, setFormData] = useState({
    username: '',
    email: '',
    usernameOrEmail: '',
    password: ''
  })
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const router = useRouter()

  // Check if user is already logged in
  useEffect(() => {
    const token = localStorage.getItem('accessToken')
    if (token) {
      router.push('/')
    }
  }, [router])

  const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setError('')

    try {
      if (isLogin) {
        // Login
        try {
          const response = await apiClient.post('/api/auth/login', {
            username_or_email: formData.usernameOrEmail,
            password: formData.password
          });

          // Store tokens
          localStorage.setItem('accessToken', response.data.access_token);
          localStorage.setItem('refreshToken', response.data.refresh_token);

          // Redirect to dashboard - the main page will automatically fetch user data
          router.push('/');
        } catch (error: any) {
          // Handle error response properly, including Pydantic validation errors
          if (error.response && error.response.data) {
            const data = error.response.data;
            if (data.detail) {
              // Handle single error message
              if (typeof data.detail === 'string') {
                setError(data.detail);
              } else if (Array.isArray(data.detail)) {
                // Handle Pydantic validation error format: {loc, msg, type}
                const messages = data.detail.map((err: any) => {
                  if (typeof err === 'object' && err.msg) {
                    // Extract field name from location if available
                    const fieldName = err.loc && Array.isArray(err.loc) ? err.loc[err.loc.length - 1] : '';
                    return fieldName ? `${fieldName}: ${err.msg}` : err.msg;
                  }
                  return String(err);
                });
                setError(messages.join('; '));
              } else {
                setError(String(data.detail));
              }
            } else if (Array.isArray(data)) {
              setError(data.map((err: any) => err.msg || err.detail || 'Validation error').join('; '));
            } else {
              setError(JSON.stringify(data));
            }
          } else {
            setError('Login failed');
          }
        }
      } else {
        // Register
        try {
          const response = await apiClient.post('/api/auth/register', {
            username: formData.username,
            email: formData.email,
            password: formData.password
          });

          setError('');
          // Switch to login after successful registration
          setIsLogin(true);
          setFormData(prev => ({
            ...prev,
            username: '',
            email: ''
          }));
        } catch (error: any) {
          // Handle error response properly, including Pydantic validation errors
          if (error.response && error.response.data) {
            const data = error.response.data;
            if (data.detail) {
              // Handle single error message
              if (typeof data.detail === 'string') {
                setError(data.detail);
              } else if (Array.isArray(data.detail)) {
                // Handle Pydantic validation error format: {loc, msg, type}
                const messages = data.detail.map((err: any) => {
                  if (typeof err === 'object' && err.msg) {
                    // Extract field name from location if available
                    const fieldName = err.loc && Array.isArray(err.loc) ? err.loc[err.loc.length - 1] : '';
                    return fieldName ? `${fieldName}: ${err.msg}` : err.msg;
                  }
                  return String(err);
                });
                setError(messages.join('; '));
              } else {
                setError(String(data.detail));
              }
            } else if (Array.isArray(data)) {
              setError(data.map((err: any) => err.msg || err.detail || 'Validation error').join('; '));
            } else {
              setError(JSON.stringify(data));
            }
          } else {
            setError('Registration failed');
          }
        }
      }
    } catch (err: any) {
      setError('An error occurred. Please try again.')
      console.error('Auth error:', err)
    } finally {
      setLoading(false)
    }
  }

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: value
    }))
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-50 to-secondary-50 flex items-center justify-center p-4">
      <div className="w-full max-w-md">
        <div className="bg-white rounded-2xl shadow-xl p-8 border border-gray-100">
          <div className="text-center mb-8">
            <h1 className="text-3xl font-bold text-gray-800 mb-2">Todo App</h1>
            <p className="text-gray-600">
              {isLogin ? 'Sign in to your account' : 'Create a new account'}
            </p>
          </div>

          {/* Toggle Login/Register */}
          <div className="flex mb-6 bg-gray-100 rounded-lg p-1">
            <button
              type="button"
              onClick={() => setIsLogin(true)}
              className={`flex-1 py-2 px-4 rounded-md text-sm font-medium transition-all ${
                isLogin
                  ? 'bg-white shadow text-primary-700'
                  : 'text-gray-600 hover:text-gray-800'
              }`}
            >
              Login
            </button>
            <button
              type="button"
              onClick={() => setIsLogin(false)}
              className={`flex-1 py-2 px-4 rounded-md text-sm font-medium transition-all ${
                !isLogin
                  ? 'bg-white shadow text-primary-700'
                  : 'text-gray-600 hover:text-gray-800'
              }`}
            >
              Register
            </button>
          </div>

          {/* Error Message */}
          {error && (
            <div className="mb-6 bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg text-sm">
              {error}
            </div>
          )}

          <form onSubmit={handleSubmit}>
            {!isLogin && (
              <>
                <div className="mb-4">
                  <label className="block text-sm font-medium text-gray-700 mb-2">Username</label>
                  <div className="relative">
                    <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                      <FiUser className="text-gray-400" />
                    </div>
                    <input
                      type="text"
                      name="username"
                      value={formData.username}
                      onChange={handleChange}
                      placeholder="Enter your username"
                      className="w-full pl-10 pr-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors duration-200 text-gray-900 bg-white"
                      required={!isLogin}
                    />
                  </div>
                </div>

                <div className="mb-4">
                  <label className="block text-sm font-medium text-gray-700 mb-2">Email</label>
                  <div className="relative">
                    <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                      <FiMail className="text-gray-400" />
                    </div>
                    <input
                      type="email"
                      name="email"
                      value={formData.email}
                      onChange={handleChange}
                      placeholder="Enter your email"
                      className="w-full pl-10 pr-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors duration-200 text-gray-900 bg-white"
                      required={!isLogin}
                    />
                  </div>
                </div>
              </>
            )}

            {isLogin ? (
              <div className="mb-4">
                <label className="block text-sm font-medium text-gray-700 mb-2">Username or Email</label>
                <div className="relative">
                  <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                    <FiUser className="text-gray-400" />
                  </div>
                  <input
                    type="text"
                    name="usernameOrEmail"
                    value={formData.usernameOrEmail}
                    onChange={handleChange}
                    placeholder="Enter your username or email"
                    className="w-full pl-10 pr-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors duration-200 text-gray-900 bg-white"
                    required={isLogin}
                  />
                </div>
              </div>
            ) : null}

            <div className="mb-6">
              <label className="block text-sm font-medium text-gray-700 mb-2">Password</label>
              <div className="relative">
                <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                  <FiLock className="text-gray-400" />
                </div>
                <input
                  type={showPassword ? 'text' : 'password'}
                  name="password"
                  value={formData.password}
                  onChange={handleChange}
                  placeholder="Enter your password"
                  className="w-full pl-10 pr-12 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors duration-200 text-gray-900 bg-white"
                  required
                />
                <button
                  type="button"
                  onClick={() => setShowPassword(!showPassword)}
                  className="absolute inset-y-0 right-0 pr-3 flex items-center"
                >
                  {showPassword ? <FiEyeOff className="text-gray-400" /> : <FiEye className="text-gray-400" />}
                </button>
              </div>
            </div>

            <button
              type="submit"
              disabled={loading}
              className={`w-full flex items-center justify-center px-4 py-3 border border-transparent text-base font-medium rounded-lg text-white ${
                loading
                  ? 'bg-primary-400 cursor-not-allowed'
                  : 'bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500'
              } transition-colors duration-200`}
            >
              {loading ? (
                <>
                  <FiLoader className="animate-spin mr-2" />
                  {isLogin ? 'Signing in...' : 'Creating account...'}
                </>
              ) : isLogin ? (
                'Sign In'
              ) : (
                'Create Account'
              )}
            </button>
          </form>

          <div className="mt-6 text-center text-sm text-gray-600">
            <Link href="/" className="text-primary-600 hover:text-primary-500 font-medium">
              ← Back to Home
            </Link>
          </div>
        </div>
      </div>
    </div>
  )
}