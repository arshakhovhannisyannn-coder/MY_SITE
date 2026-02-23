import React, { useState, useRef } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import { toast } from 'react-toastify';

const Register = () => {
  const [formData, setFormData] = useState({
    email: '',
    username: '',
    first_name: '',
    last_name: '',
    phone: '',
    password: '',
    password2: '',
    user_type: 'customer',
    bio: '',
  });

  const [profileImage, setProfileImage] = useState(null);
  const [imagePreview, setImagePreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const fileInputRef = useRef(null);
  const { register } = useAuth();
  const navigate = useNavigate();

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleImageChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      if (file.size > 5 * 1024 * 1024) {
        toast.error('Նկարի չափը պետք է լինի 5MB-ից քիչ');
        return;
      }
      if (!file.type.startsWith('image/')) {
        toast.error('Խնդրում ենք ընտրել նկար ֆայլ');
        return;
      }
      setProfileImage(file);
      const reader = new FileReader();
      reader.onloadend = () => {
        setImagePreview(reader.result);
      };
      reader.readAsDataURL(file);
    }
  };

  const handleRemoveImage = () => {
    setProfileImage(null);
    setImagePreview(null);
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (formData.password !== formData.password2) {
      toast.error('Գաղտնաբառերը չեն համընկնում');
      return;
    }

    setLoading(true);

    try {
      const submitData = {
        ...formData,
        email: formData.email.trim(),
        username: formData.username.trim(),
        first_name: formData.first_name.trim(),
        last_name: formData.last_name.trim(),
      };

      // Կարևոր է՝ վերջում ավելացնել / նշանը URL-ի համար
      await register(submitData);
      toast.success('Գրանցումը հաջողվեց');

      if (formData.user_type === 'provider') {
        navigate('/provider/dashboard');
      } else {
        navigate('/dashboard');
      }
    } catch (error) {
      console.error('Registration error:', error);
      toast.error(error.response?.data?.detail || 'Գրանցման սխալ: Ստուգեք տվյալները');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md w-full">
        <div className="bg-white rounded-2xl shadow-lg p-8">
          <div className="text-center mb-8">
            <h2 className="text-3xl font-bold text-gray-900">Ստեղծել հաշիվ</h2>
            <p className="mt-2 text-gray-600">
              Արդեն ունե՞ք հաշիվ?{' '}
              <Link to="/login" className="font-medium text-blue-600 hover:text-blue-500">
                Մուտք գործել
              </Link>
            </p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-5">
            {/* Հաշվի տեսակ */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Հաշվի տեսակ</label>
              <select
                name="user_type"
                className="w-full px-4 py-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-blue-500"
                value={formData.user_type}
                onChange={handleChange}
              >
                <option value="customer">Հաճախորդ</option>
                <option value="provider">Ծառայություններ մատուցող</option>
              </select>
            </div>

            {/* Նկարի վերբեռնում */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Պրոֆիլի նկար</label>
              <div className="flex items-center gap-4">
                <div className="w-20 h-20 rounded-full bg-gray-100 flex items-center justify-center border-2 border-dashed border-gray-300 overflow-hidden">
                  {imagePreview ? (
                    <img src={imagePreview} alt="Preview" className="w-full h-full object-cover" />
                  ) : (
                    <span className="text-gray-400 text-xs text-center">Նկար</span>
                  )}
                </div>
                <div className="flex-1">
                  <input
                    type="file"
                    ref={fileInputRef}
                    onChange={handleImageChange}
                    accept="image/*"
                    className="hidden"
                    id="profile-image"
                  />
                  <label htmlFor="profile-image" className="inline-flex px-4 py-2 bg-blue-50 text-blue-700 rounded-lg cursor-pointer text-sm font-medium">
                    Վերբեռնել նկար
                  </label>
                </div>
              </div>
            </div>

            {/* Անուն Ազգանուն */}
            <div className="grid grid-cols-2 gap-4">
              <input
                name="first_name"
                placeholder="Անուն"
                required
                className="w-full px-4 py-3 border border-gray-300 rounded-xl"
                value={formData.first_name}
                onChange={handleChange}
              />
              <input
                name="last_name"
                placeholder="Ազգանուն"
                required
                className="w-full px-4 py-3 border border-gray-300 rounded-xl"
                value={formData.last_name}
                onChange={handleChange}
              />
            </div>

            {/* Էլ. փոստ */}
            <input
              name="email"
              type="email"
              placeholder="Էլ. փոստ"
              required
              className="w-full px-4 py-3 border border-gray-300 rounded-xl"
              value={formData.email}
              onChange={handleChange}
            />

            {/* Username */}
            <input
              name="username"
              placeholder="Օգտանուն (Username)"
              required
              className="w-full px-4 py-3 border border-gray-300 rounded-xl"
              value={formData.username}
              onChange={handleChange}
            />

            {/* Հեռախոս */}
            <input
              name="phone"
              placeholder="Հեռախոսահամար"
              className="w-full px-4 py-3 border border-gray-300 rounded-xl"
              value={formData.phone}
              onChange={handleChange}
            />

            {/* Գաղտնաբառեր */}
            <input
              name="password"
              type="password"
              placeholder="Գաղտնաբառ"
              required
              className="w-full px-4 py-3 border border-gray-300 rounded-xl"
              value={formData.password}
              onChange={handleChange}
            />
            <input
              name="password2"
              type="password"
              placeholder="Հաստատել գաղտնաբառը"
              required
              className="w-full px-4 py-3 border border-gray-300 rounded-xl"
              value={formData.password2}
              onChange={handleChange}
            />

            <button
              type="submit"
              disabled={loading}
              className="w-full bg-blue-600 hover:bg-blue-700 text-white font-semibold py-3 rounded-xl disabled:opacity-50"
            >
              {loading ? 'Մշակվում է...' : 'Ստեղծել հաշիվ'}
            </button>
          </form>
        </div>
      </div>
    </div>
  );
};

export default Register;