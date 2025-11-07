import React, { useState } from 'react';
import { validateEmail, validateE164Phone } from '../utils/api';

/**
 * Lead Capture Modal with E.164 phone validation
 * Shown after quiz completion, before results
 */
function LeadCaptureModal({ onSubmit, loading }) {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    phone: '',
  });

  const [errors, setErrors] = useState({});
  const [touched, setTouched] = useState({});

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));

    // Clear error when user starts typing
    if (errors[name]) {
      setErrors((prev) => ({
        ...prev,
        [name]: '',
      }));
    }
  };

  const handleBlur = (field) => {
    setTouched((prev) => ({
      ...prev,
      [field]: true,
    }));
    validateField(field, formData[field]);
  };

  const validateField = (field, value) => {
    const newErrors = { ...errors };

    switch (field) {
      case 'name':
        if (!value.trim()) {
          newErrors.name = 'Name is required';
        } else {
          delete newErrors.name;
        }
        break;

      case 'email':
        if (!value.trim()) {
          newErrors.email = 'Email is required';
        } else if (!validateEmail(value)) {
          newErrors.email = 'Please enter a valid email address';
        } else {
          delete newErrors.email;
        }
        break;

      case 'phone':
        if (value.trim() && !validateE164Phone(value)) {
          newErrors.phone =
            'Phone must be in E.164 format (e.g., +12025551234)';
        } else {
          delete newErrors.phone;
        }
        break;

      default:
        break;
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const validateForm = () => {
    const allErrors = {};

    if (!formData.name.trim()) {
      allErrors.name = 'Name is required';
    }

    if (!formData.email.trim()) {
      allErrors.email = 'Email is required';
    } else if (!validateEmail(formData.email)) {
      allErrors.email = 'Please enter a valid email address';
    }

    if (formData.phone.trim() && !validateE164Phone(formData.phone)) {
      allErrors.phone =
        'Phone must be in E.164 format (e.g., +12025551234)';
    }

    setErrors(allErrors);
    setTouched({
      name: true,
      email: true,
      phone: true,
    });

    return Object.keys(allErrors).length === 0;
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    if (validateForm()) {
      onSubmit(formData);
    }
  };

  return (
    <div className="modal-overlay">
      <div className="modal-content">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">
          Almost Done! 🎉
        </h2>
        <p className="text-gray-600 mb-6">
          Enter your details to receive your personalized test recommendations
        </p>

        <form onSubmit={handleSubmit} className="space-y-4">
          {/* Name Input */}
          <div>
            <label
              htmlFor="name"
              className="block text-sm font-medium text-gray-700 mb-1"
            >
              Full Name <span className="text-red-500">*</span>
            </label>
            <input
              type="text"
              id="name"
              name="name"
              value={formData.name}
              onChange={handleChange}
              onBlur={() => handleBlur('name')}
              className={`input-field ${
                touched.name && errors.name ? 'error' : ''
              }`}
              placeholder="Enter your full name"
              disabled={loading}
            />
            {touched.name && errors.name && (
              <p className="error-message">{errors.name}</p>
            )}
          </div>

          {/* Email Input */}
          <div>
            <label
              htmlFor="email"
              className="block text-sm font-medium text-gray-700 mb-1"
            >
              Email Address <span className="text-red-500">*</span>
            </label>
            <input
              type="email"
              id="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              onBlur={() => handleBlur('email')}
              className={`input-field ${
                touched.email && errors.email ? 'error' : ''
              }`}
              placeholder="your@email.com"
              disabled={loading}
            />
            {touched.email && errors.email && (
              <p className="error-message">{errors.email}</p>
            )}
          </div>

          {/* Phone Input (Optional) */}
          <div>
            <label
              htmlFor="phone"
              className="block text-sm font-medium text-gray-700 mb-1"
            >
              Phone Number (Optional)
            </label>
            <input
              type="tel"
              id="phone"
              name="phone"
              value={formData.phone}
              onChange={handleChange}
              onBlur={() => handleBlur('phone')}
              className={`input-field ${
                touched.phone && errors.phone ? 'error' : ''
              }`}
              placeholder="+12025551234 (E.164 format)"
              disabled={loading}
            />
            {touched.phone && errors.phone && (
              <p className="error-message">{errors.phone}</p>
            )}
            <p className="text-xs text-gray-500 mt-1">
              Format: +[country code][number] (e.g., +12025551234)
            </p>
          </div>

          {/* Submit Button */}
          <button
            type="submit"
            disabled={loading}
            className="btn-primary mt-6"
          >
            {loading ? (
              <div className="flex items-center justify-center">
                <div className="spinner w-5 h-5 border-2 mr-2"></div>
                Processing...
              </div>
            ) : (
              'Get My Recommendations'
            )}
          </button>
        </form>

        <p className="text-xs text-gray-500 mt-4 text-center">
          We'll never share your information with third parties
        </p>
      </div>
    </div>
  );
}

export default LeadCaptureModal;
