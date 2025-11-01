import api from '../api'
export async function register(email,password){ return (await api.post('/auth/register',{email,password})).data }
export async function login(email,password){ return (await api.post('/auth/login',{email,password})).data }
export async function verifyTOTP(userId,token){ return (await api.post('/auth/totp/verify',{userId,token})).data }
