import React, { useState, useEffect, useRef } from 'react';

const SearchBar = ({ onSearch, isLoading, onMediaTypeChange }) => {
    const [query, setQuery] = useState('');
    const [mediaType, setMediaType] = useState('image');
    const [suggestions, setSuggestions] = useState([]);
    const [showSuggestions, setShowSuggestions] = useState(false);
    const wrapperRef = useRef(null);

    const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

    const mediaTypes = [
        { value: 'image', label: 'Images', icon: '🖼️' },
        { value: 'video', label: 'Videos', icon: '🎬' }
    ];

    const placeholders = {
        image: 'Search for stunning photos... (e.g., "sunset city", "ocean waves")',
        video: 'Search for amazing videos... (e.g., "nature timelapse", "city life")'
    };

    useEffect(() => {
        const handleClickOutside = (event) => {
            if (wrapperRef.current && !wrapperRef.current.contains(event.target)) {
                setShowSuggestions(false);
            }
        };
        document.addEventListener('mousedown', handleClickOutside);
        return () => document.removeEventListener('mousedown', handleClickOutside);
    }, []);

    useEffect(() => {
        const fetchSuggestions = async () => {
            if (query.length > 2) {
                try {
                    const res = await fetch(`${API_URL}/suggestions?query=${encodeURIComponent(query)}`);
                    const data = await res.json();
                    setSuggestions(data);
                    setShowSuggestions(true);
                } catch (err) {
                    console.error('Error fetching suggestions:', err);
                }
            } else {
                setSuggestions([]);
                setShowSuggestions(false);
            }
        };

        const timeoutId = setTimeout(fetchSuggestions, 500);
        return () => clearTimeout(timeoutId);
    }, [query]);

    const handleSubmit = (e) => {
        e.preventDefault();
        if (query.trim()) {
            setShowSuggestions(false);
            onSearch(query, mediaType);
        }
    };

    const handleSuggestionClick = (suggestion) => {
        setQuery(suggestion);
        setShowSuggestions(false);
        onSearch(suggestion, mediaType);
    };

    const handleMediaTypeChange = (type) => {
        setMediaType(type);
        if (onMediaTypeChange) {
            onMediaTypeChange(type);
        }
    };

    const isOpen = showSuggestions && suggestions.length > 0;

    return (
        <div className="w-full max-w-3xl mx-auto mb-8" ref={wrapperRef}>
            {/* Media Type Selector */}
            <div className="flex justify-center gap-2 mb-4">
                {mediaTypes.map((type) => (
                    <button
                        key={type.value}
                        onClick={() => handleMediaTypeChange(type.value)}
                        className={`px-4 sm:px-6 py-2.5 sm:py-2 rounded-xl font-semibold transition-all touch-manipulation text-sm sm:text-base ${mediaType === type.value
                            ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white shadow-lg scale-105'
                            : 'bg-white text-gray-700 hover:bg-gray-100 border-2 border-gray-200'
                            }`}
                    >
                        <span className="mr-1 sm:mr-2">{type.icon}</span>
                        {type.label}
                    </button>
                ))}
            </div>

            {/* Search Form */}
            <form onSubmit={handleSubmit} className="relative group">
                <div className={`absolute inset-0 bg-gradient-to-r from-blue-600 to-purple-600 rounded-2xl blur-lg opacity-30 group-hover:opacity-50 transition-opacity ${isLoading ? 'pulse-glow' : ''}`}></div>
                <div className="relative glass-effect rounded-2xl p-2 z-20">
                    <div className="flex items-center gap-2 sm:gap-3">
                        <div className="pl-3 sm:pl-4">
                            <svg className={`w-5 h-5 sm:w-6 sm:h-6 text-purple-600 ${isLoading ? 'animate-spin' : ''}`} fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                {isLoading ? (
                                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
                                ) : (
                                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                                )}
                            </svg>
                        </div>
                        <input
                            type="text"
                            value={query}
                            onChange={(e) => setQuery(e.target.value)}
                            onFocus={() => {
                                if (suggestions.length > 0) setShowSuggestions(true);
                            }}
                            placeholder={placeholders[mediaType]}
                            className="flex-1 px-2 sm:px-4 py-3 sm:py-4 text-base sm:text-lg bg-transparent focus:outline-none text-gray-800 placeholder-gray-400"
                            disabled={isLoading}
                        />
                        <button
                            type="submit"
                            disabled={isLoading || !query.trim()}
                            className="px-5 sm:px-8 py-3 sm:py-4 bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-xl font-semibold shadow-lg hover:shadow-xl transform hover:-translate-y-0.5 transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none touch-manipulation text-sm sm:text-base"
                        >
                            {isLoading ? (
                                <span className="flex items-center gap-2">
                                    <svg className="animate-spin h-4 w-4 sm:h-5 sm:w-5" viewBox="0 0 24 24">
                                        <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none"></circle>
                                        <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                                    </svg>
                                    <span className="hidden sm:inline">Searching...</span>
                                </span>
                            ) : (
                                'Search'
                            )}
                        </button>
                    </div>
                </div>

                {/* Suggestions Dropdown */}
                <div className={`absolute top-full left-0 right-0 mt-2 bg-white rounded-xl shadow-2xl border border-gray-100 overflow-hidden z-30 transition-all duration-200 ease-in-out origin-top transform
                    ${isOpen
                        ? 'opacity-100 translate-y-0 scale-100 pointer-events-auto'
                        : 'opacity-0 -translate-y-2 scale-95 pointer-events-none'
                    }
                `}>
                    {suggestions.map((suggestion, index) => (
                        <button
                            key={index}
                            type="button"
                            onClick={() => handleSuggestionClick(suggestion)}
                            className="w-full text-left px-4 sm:px-6 py-3 sm:py-3 hover:bg-gray-50 flex items-center gap-3 transition-colors border-b border-gray-50 last:border-0 touch-manipulation"
                        >
                            <svg className="w-4 h-4 text-gray-400 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                            </svg>
                            <span className="text-gray-700 text-sm sm:text-base">{suggestion}</span>
                        </button>
                    ))}
                </div>
            </form>
            {isLoading && (
                <div className="mt-3 text-center">
                    <p className="text-xs sm:text-sm text-gray-600 animate-pulse">
                        🤖 AI is searching for {mediaTypes.find(t => t.value === mediaType)?.label.toLowerCase()}...
                    </p>
                </div>
            )}
        </div>
    );
};

export default SearchBar;
