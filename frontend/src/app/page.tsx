'use client'

import { useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'
import { FiPlus, FiTrash2, FiEdit2, FiCheck, FiX, FiLogOut, FiLoader } from 'react-icons/fi'
import apiClient from '../lib/api-client'

// Define TypeScript interfaces
interface User {
  id: number
  username: string
  email: string
  created_at: string
}

interface Todo {
  id: number
  title: string
  description: string
  completed: boolean  // This is derived from status field for UI convenience
  user_id: number
  created_at: string
  updated_at: string
  status: string
  priority?: string  // Priority field from backend
}

export default function TodoApp() {
  const [user, setUser] = useState<User | null>(null)
  const [todos, setTodos] = useState<Todo[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [newTodo, setNewTodo] = useState({ title: '', description: '' })
  const [editingTodo, setEditingTodo] = useState<Todo | null>(null)
  const [editForm, setEditForm] = useState({ title: '', description: '' })
  const [isAdding, setIsAdding] = useState(false)
  const [isEditing, setIsEditing] = useState(false)

  const router = useRouter()
  const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

  // Check authentication status on mount
  useEffect(() => {
    const token = localStorage.getItem('accessToken')
    if (!token) {
      router.push('/login')
      return
    }

    // Verify token and fetch user info
    verifyTokenAndFetchUser()
  }, []) // Run only once on mount

  const verifyTokenAndFetchUser = async () => {
    try {
      const token = localStorage.getItem('accessToken')
      if (!token) throw new Error('No token found')

      const response = await apiClient.get(`/api/auth/verify`)

      // Ensure the user ID is a valid integer before setting
      if (!response.data.id || typeof response.data.id !== 'number' || response.data.id <= 0) {
        throw new Error('Invalid user ID received from server')
      }

      setUser(response.data)
      fetchTodos()
    } catch (err: any) {
      console.error('Authentication failed:', err)
      localStorage.removeItem('accessToken')
      localStorage.removeItem('refreshToken')
      router.push('/login')
    }
  }

  const fetchTodos = async () => {
    try {
      setLoading(true)
      const token = localStorage.getItem('accessToken')
      if (!token) throw new Error('No token found')

      const response = await apiClient.get(`/api/tasks`)

      // Transform backend status field to completed boolean for frontend
      const transformedTodos = response.data.map((todo: any) => ({
        ...todo,
        completed: todo.status === 'complete'
      }));
      setTodos(transformedTodos)
      setError(null)
    } catch (err: any) {
      console.error('Failed to fetch todos:', err)
      if (err.response?.data) {
        if (typeof err.response.data === 'object' && err.response.data !== null) {
          if (err.response.data.detail) {
            // Handle single error message or Pydantic validation errors
            if (typeof err.response.data.detail === 'string') {
              setError(err.response.data.detail)
            } else if (Array.isArray(err.response.data.detail)) {
              // Handle Pydantic validation error format: {loc, msg, type}
              const messages = err.response.data.detail.map((err: any) => {
                if (typeof err === 'object' && err.msg) {
                  // Extract field name from location if available
                  const fieldName = err.loc && Array.isArray(err.loc) ? err.loc[err.loc.length - 1] : '';
                  return fieldName ? `${fieldName}: ${err.msg}` : err.msg;
                }
                return String(err);
              });
              setError(messages.join('; '));
            } else {
              setError(String(err.response.data.detail))
            }
          } else if (Array.isArray(err.response.data)) {
            setError(err.response.data.map((item: any) => item.msg || item.detail || 'Error').join('; '))
          } else {
            setError(JSON.stringify(err.response.data))
          }
        } else {
          setError('Failed to load todos')
        }
      } else {
        setError('Failed to load todos')
      }
    } finally {
      setLoading(false)
    }
  }

  const handleLogout = () => {
    localStorage.removeItem('accessToken')
    localStorage.removeItem('refreshToken')
    router.push('/login')
  }

  const handleAddTodo = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!newTodo.title.trim()) return

    try {
      setIsAdding(true)

      // Ensure user is available before making the request
      if (!user || !user.id) {
        // Try to fetch user data again if not available
        await verifyTokenAndFetchUser();
        if (!user || !user.id) {
          throw new Error('User not authenticated or user ID not available')
        }
      }

      // Additional validation to ensure user.id is a positive integer
      console.log('Attempting to add task for user ID:', user.id, 'Type:', typeof user.id);
      if (typeof user.id !== 'number' || user.id <= 0 || isNaN(user.id)) {
        throw new Error(`Invalid user ID: ${user.id}. Expected a positive integer.`)
      }

      // Ensure user.id is an integer by converting to number
      const userId = Number(user.id);
      if (isNaN(userId) || userId <= 0) {
        throw new Error(`User ID conversion failed: ${user.id} -> ${userId}`)
      }

      const response = await apiClient.post(`/api/tasks`, {
        title: newTodo.title,
        description: newTodo.description
      })

      // Transform backend response to include completed boolean for frontend
      const newTodoWithCompleted = {
        ...response.data,
        completed: response.data.status === 'complete'
      };
      setTodos([newTodoWithCompleted, ...todos])
      setNewTodo({ title: '', description: '' })
      setError(null)
    } catch (err: any) {
      console.error('Failed to add todo:', err)
      if (err.response?.data) {
        if (typeof err.response.data === 'object' && err.response.data !== null) {
          if (err.response.data.detail) {
            // Handle single error message or Pydantic validation errors
            if (typeof err.response.data.detail === 'string') {
              setError(err.response.data.detail)
            } else if (Array.isArray(err.response.data.detail)) {
              // Handle Pydantic validation error format: {loc, msg, type}
              const messages = err.response.data.detail.map((err: any) => {
                if (typeof err === 'object' && err.msg) {
                  // Extract field name from location if available
                  const fieldName = err.loc && Array.isArray(err.loc) ? err.loc[err.loc.length - 1] : '';
                  return fieldName ? `${fieldName}: ${err.msg}` : err.msg;
                }
                return String(err);
              });
              setError(messages.join('; '));
            } else {
              setError(String(err.response.data.detail))
            }
          } else if (Array.isArray(err.response.data)) {
            setError(err.response.data.map((item: any) => item.msg || item.detail || 'Error').join('; '))
          } else {
            setError(JSON.stringify(err.response.data))
          }
        } else {
          setError('Failed to add todo')
        }
      } else {
        setError(err.message || 'Failed to add todo')
      }
    } finally {
      setIsAdding(false)
    }
  }

  const handleToggleComplete = async (todoId: number, currentStatus: boolean) => {
    try {
      const token = localStorage.getItem('accessToken')
      if (!token) throw new Error('No token found')

      const response = await apiClient.patch(`/api/tasks/${todoId}`, {
        status: !currentStatus ? 'complete' : 'incomplete'
      })

      setTodos(todos.map(todo =>
        todo.id === todoId ? { ...todo, completed: !currentStatus, status: !currentStatus ? 'complete' : 'incomplete' } : todo
      ))
    } catch (err: any) {
      console.error('Failed to update todo:', err)
      if (err.response?.data) {
        if (typeof err.response.data === 'object' && err.response.data !== null) {
          if (err.response.data.detail) {
            // Handle single error message or Pydantic validation errors
            if (typeof err.response.data.detail === 'string') {
              setError(err.response.data.detail)
            } else if (Array.isArray(err.response.data.detail)) {
              // Handle Pydantic validation error format: {loc, msg, type}
              const messages = err.response.data.detail.map((err: any) => {
                if (typeof err === 'object' && err.msg) {
                  // Extract field name from location if available
                  const fieldName = err.loc && Array.isArray(err.loc) ? err.loc[err.loc.length - 1] : '';
                  return fieldName ? `${fieldName}: ${err.msg}` : err.msg;
                }
                return String(err);
              });
              setError(messages.join('; '));
            } else {
              setError(String(err.response.data.detail))
            }
          } else if (Array.isArray(err.response.data)) {
            setError(err.response.data.map((item: any) => item.msg || item.detail || 'Error').join('; '))
          } else {
            setError(JSON.stringify(err.response.data))
          }
        } else {
          setError('Failed to update todo')
        }
      } else {
        setError('Failed to update todo')
      }
    }
  }

  const handleDeleteTodo = async (todoId: number) => {
    if (!window.confirm('Are you sure you want to delete this task?')) return

    try {
      const token = localStorage.getItem('accessToken')
      if (!token) throw new Error('No token found')

      await apiClient.delete(`/api/tasks/${todoId}`)

      setTodos(todos.filter(todo => todo.id !== todoId))
    } catch (err: any) {
      console.error('Failed to delete todo:', err)
      if (err.response?.data) {
        if (typeof err.response.data === 'object' && err.response.data !== null) {
          if (err.response.data.detail) {
            // Handle single error message or Pydantic validation errors
            if (typeof err.response.data.detail === 'string') {
              setError(err.response.data.detail)
            } else if (Array.isArray(err.response.data.detail)) {
              // Handle Pydantic validation error format: {loc, msg, type}
              const messages = err.response.data.detail.map((err: any) => {
                if (typeof err === 'object' && err.msg) {
                  // Extract field name from location if available
                  const fieldName = err.loc && Array.isArray(err.loc) ? err.loc[err.loc.length - 1] : '';
                  return fieldName ? `${fieldName}: ${err.msg}` : err.msg;
                }
                return String(err);
              });
              setError(messages.join('; '));
            } else {
              setError(String(err.response.data.detail))
            }
          } else if (Array.isArray(err.response.data)) {
            setError(err.response.data.map((item: any) => item.msg || item.detail || 'Error').join('; '))
          } else {
            setError(JSON.stringify(err.response.data))
          }
        } else {
          setError('Failed to delete todo')
        }
      } else {
        setError('Failed to delete todo')
      }
    }
  }

  const startEditing = (todo: Todo) => {
    setEditingTodo(todo)
    setEditForm({ title: todo.title, description: todo.description })
  }

  const handleUpdateTodo = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!editingTodo) return

    try {
      setIsEditing(true)
      const token = localStorage.getItem('accessToken')
      if (!token) throw new Error('No token found')

      const response = await apiClient.put(`/api/tasks/${editingTodo.id}`, {
        title: editForm.title,
        description: editForm.description,
        status: editingTodo.status
      })

      // Transform backend response to include completed boolean for frontend
      const updatedTodoWithCompleted = {
        ...response.data,
        completed: response.data.status === 'complete'
      };
      setTodos(todos.map(todo =>
        todo.id === editingTodo.id ? updatedTodoWithCompleted : todo
      ))
      setEditingTodo(null)
      setEditForm({ title: '', description: '' })
      setError(null)
    } catch (err: any) {
      console.error('Failed to update todo:', err)
      if (err.response?.data) {
        if (typeof err.response.data === 'object' && err.response.data !== null) {
          if (err.response.data.detail) {
            // Handle single error message or Pydantic validation errors
            if (typeof err.response.data.detail === 'string') {
              setError(err.response.data.detail)
            } else if (Array.isArray(err.response.data.detail)) {
              // Handle Pydantic validation error format: {loc, msg, type}
              const messages = err.response.data.detail.map((err: any) => {
                if (typeof err === 'object' && err.msg) {
                  // Extract field name from location if available
                  const fieldName = err.loc && Array.isArray(err.loc) ? err.loc[err.loc.length - 1] : '';
                  return fieldName ? `${fieldName}: ${err.msg}` : err.msg;
                }
                return String(err);
              });
              setError(messages.join('; '));
            } else {
              setError(String(err.response.data.detail))
            }
          } else if (Array.isArray(err.response.data)) {
            setError(err.response.data.map((item: any) => item.msg || item.detail || 'Error').join('; '))
          } else {
            setError(JSON.stringify(err.response.data))
          }
        } else {
          setError('Failed to update todo')
        }
      } else {
        setError('Failed to update todo')
      }
    } finally {
      setIsEditing(false)
    }
  }

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric'
    })
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-primary-50 to-secondary-50 flex items-center justify-center">
        <div className="text-center">
          <FiLoader className="animate-spin mx-auto text-4xl text-primary-600 mb-4" />
          <p className="text-lg text-gray-600">Loading your tasks...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-50 to-secondary-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <h1 className="text-2xl font-bold text-gray-900">Todo App</h1>
            </div>
            <div className="flex items-center space-x-4">
              {user && (
                <div className="text-sm text-gray-600">
                  Welcome, <span className="font-medium">{user.username}</span>
                </div>
              )}
              <button
                onClick={handleLogout}
                className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 transition-colors duration-200"
              >
                <FiLogOut className="mr-2" />
                Logout
              </button>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Add Todo Form */}
        <div className="bg-white rounded-xl shadow-lg p-6 mb-8 border border-gray-100">
          <h2 className="text-xl font-semibold text-gray-800 mb-4">Add New Task</h2>
          <form onSubmit={handleAddTodo} className="space-y-4">
            <div>
              <input
                type="text"
                value={newTodo.title}
                onChange={(e) => setNewTodo({ ...newTodo, title: e.target.value })}
                placeholder="Task title..."
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors duration-200 text-gray-900"
                required
              />
            </div>
            <div>
              <textarea
                value={newTodo.description}
                onChange={(e) => setNewTodo({ ...newTodo, description: e.target.value })}
                placeholder="Task description..."
                rows={3}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors duration-200 text-gray-900"
              />
            </div>
            <button
              type="submit"
              disabled={isAdding || !user}
              className={`inline-flex items-center px-6 py-3 border border-transparent text-base font-medium rounded-lg text-white ${
                isAdding || !user
                  ? 'bg-primary-400 cursor-not-allowed'
                  : 'bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500'
              } transition-colors duration-200`}
            >
              {isAdding ? (
                <>
                  <FiLoader className="animate-spin mr-2" />
                  Adding...
                </>
              ) : !user ? (
                <>
                  <FiLoader className="animate-spin mr-2" />
                  Loading...
                </>
              ) : (
                <>
                  <FiPlus className="mr-2" />
                  Add Task
                </>
              )}
            </button>
          </form>
        </div>

        {/* Error Message */}
        {error && (
          <div className="mb-6 bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg">
            {error}
          </div>
        )}

        {/* Todo List */}
        <div className="bg-white rounded-xl shadow-lg overflow-hidden border border-gray-100">
          <div className="px-6 py-4 border-b border-gray-200">
            <h2 className="text-xl font-semibold text-gray-800">Your Tasks ({todos.length})</h2>
          </div>

          {todos.length === 0 ? (
            <div className="p-12 text-center">
              <div className="text-gray-400 mb-4">
                <svg className="mx-auto h-12 w-12" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                </svg>
              </div>
              <h3 className="text-lg font-medium text-gray-900 mb-2">No tasks yet</h3>
              <p className="text-gray-500">Add your first task to get started!</p>
            </div>
          ) : (
            <ul className="divide-y divide-gray-200">
              {todos.map((todo) => (
                <li key={todo.id} className="p-6 hover:bg-gray-50 transition-colors duration-200">
                  {editingTodo?.id === todo.id ? (
                    // Edit Form
                    <form onSubmit={handleUpdateTodo} className="space-y-4">
                      <div>
                        <input
                          type="text"
                          value={editForm.title}
                          onChange={(e) => setEditForm({ ...editForm, title: e.target.value })}
                          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500 text-gray-900"
                          required
                        />
                      </div>
                      <div>
                        <textarea
                          value={editForm.description}
                          onChange={(e) => setEditForm({ ...editForm, description: e.target.value })}
                          rows={3}
                          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500 text-gray-900"
                        />
                      </div>
                      <div className="flex space-x-2">
                        <button
                          type="submit"
                          disabled={isEditing}
                          className={`inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white ${
                            isEditing
                              ? 'bg-primary-400 cursor-not-allowed'
                              : 'bg-primary-600 hover:bg-primary-700'
                          }`}
                        >
                          {isEditing ? 'Updating...' : 'Save'}
                        </button>
                        <button
                          type="button"
                          onClick={() => setEditingTodo(null)}
                          className="inline-flex items-center px-4 py-2 border border-gray-300 text-sm font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50"
                        >
                          Cancel
                        </button>
                      </div>
                    </form>
                  ) : (
                    // Todo Display
                    <div className="flex items-start space-x-4">
                      <button
                        onClick={() => handleToggleComplete(todo.id, todo.completed)}
                        className={`flex-shrink-0 w-6 h-6 rounded-full border-2 flex items-center justify-center transition-colors duration-200 ${
                          todo.completed
                            ? 'bg-green-500 border-green-500 text-white'
                            : 'border-gray-300 hover:border-primary-500'
                        }`}
                      >
                        {todo.completed && <FiCheck className="text-white text-xs" />}
                      </button>

                      <div className="flex-1 min-w-0">
                        <h3 className={`text-lg font-medium ${todo.completed ? 'line-through text-gray-500' : 'text-gray-900'}`}>
                          {todo.title}
                        </h3>
                        <p className={`mt-1 text-gray-600 ${todo.completed ? 'line-through' : ''}`}>
                          {todo.description}
                        </p>
                        <div className="mt-2 flex items-center text-sm text-gray-500">
                          <span>Created: {formatDate(todo.created_at)}</span>
                          {todo.completed && (
                            <span className="ml-4 inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                              Completed
                            </span>
                          )}
                        </div>
                      </div>

                      <div className="flex space-x-2">
                        <button
                          onClick={() => startEditing(todo)}
                          className="p-2 text-gray-400 hover:text-primary-600 transition-colors duration-200"
                          title="Edit"
                        >
                          <FiEdit2 size={18} />
                        </button>
                        <button
                          onClick={() => handleDeleteTodo(todo.id)}
                          className="p-2 text-gray-400 hover:text-red-600 transition-colors duration-200"
                          title="Delete"
                        >
                          <FiTrash2 size={18} />
                        </button>
                      </div>
                    </div>
                  )}
                </li>
              ))}
            </ul>
          )}
        </div>
      </main>
    </div>
  )
}