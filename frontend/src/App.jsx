import React, { useState, useEffect } from 'react';
import SearchBar from './components/SearchBar';
import MediaCard from './components/MediaCard';
import ImageModal from './components/ImageModal';
import LoadingSkeleton from './components/LoadingSkeleton';
import ProgressBar from './components/ProgressBar';

function App() {
  const [results, setResults] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [hasSearched, setHasSearched] = useState(false);
  const [selectedImage, setSelectedImage] = useState(null);
  const [currentSlide, setCurrentSlide] = useState(0);

  const sampleImages = [
    'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800&q=80',
    'https://images.unsplash.com/photo-1469474968028-56623f02e42e?w=800&q=80',
    'https://images.unsplash.com/photo-1501594907352-04cda38ebc29?w=800&q=80',
    'https://images.unsplash.com/photo-1472214103451-9374bd1c798e?w=800&q=80',
    'https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=800&q=80'
  ];

  useEffect(() => {
    if (!hasSearched) {
      const interval = setInterval(() => {
        setCurrentSlide((prev) => (prev + 1) % sampleImages.length);
      }, 3000);
      return () => clearInterval(interval);
    }
  }, [hasSearched, sampleImages.length]);
  const [searchQuery, setSearchQuery] = useState('');

  const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

  const handleSearch = async (query) => {
    setIsLoading(true);
    setHasSearched(true);
    setSearchQuery(query);
    setResults([]);

    try {
      const response = await fetch(`${API_URL}/search`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query, limit: 100 }),
      });
      const data = await response.json();
      setResults(data);
    } catch (error) {
      console.error('Error searching:', error);
      alert('Search failed. Please make sure the backend is running.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen p-4 md:p-8">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <header className="text-center mb-8 fade-in">
          <div className="inline-block mb-4">
            <div className="relative">
              <div className="absolute inset-0 bg-gradient-to-r from-blue-600 to-purple-600 blur-xl opacity-20"></div>
              <h1 className="relative text-4xl md:text-5xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 mb-3">
                Stock Media AI
              </h1>
            </div>
          </div>
          <p className="text-lg md:text-xl text-gray-600 max-w-2xl mx-auto mb-3">
            Search <span className="font-semibold text-purple-600">Pexels</span>, <span className="font-semibold text-green-600">Pixabay</span>, and <span className="font-semibold text-orange-600">Unsplash</span> simultaneously
          </p>
          <p className="text-sm text-gray-500">
            Powered by AI • Multi-source search • Download in any format
          </p>
        </header>

        {/* Search Bar */}
        <SearchBar onSearch={handleSearch} isLoading={isLoading} />

        {/* Progress Bar */}
        <ProgressBar isActive={isLoading} />

        {/* Stats */}
        {hasSearched && !isLoading && results.length > 0 && (
          <div className="mb-8 text-center fade-in">
            <div className="inline-flex items-center gap-4 px-6 py-3 glass-effect rounded-full">
              <span className="text-sm font-semibold text-gray-700">
                Found <span className="text-purple-600">{results.length}</span> results for "{searchQuery}"
              </span>
              <div className="flex gap-2">
                {['Pexels', 'Pixabay', 'Unsplash'].map((source) => {
                  const count = results.filter(r => r.source === source).length;
                  if (count === 0) return null;
                  return (
                    <span key={source} className="px-2 py-1 bg-gradient-to-r from-blue-600 to-purple-600 text-white text-xs rounded-full">
                      {source}: {count}
                    </span>
                  );
                })}
              </div>
            </div>
          </div>
        )}

        {/* Loading State */}
        {isLoading && <LoadingSkeleton />}

        {/* No Results */}
        {hasSearched && !isLoading && results.length === 0 && (
          <div className="text-center mt-20 fade-in">
            <div className="inline-block p-8 glass-effect rounded-2xl">
              <svg className="w-20 h-20 mx-auto mb-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.172 16.172a4 4 0 015.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <h3 className="text-2xl font-bold text-gray-700 mb-2">No results found</h3>
              <p className="text-gray-500">Try a different search term or check your connection</p>
            </div>
          </div>
        )}

        {/* Results Grid */}
        {!isLoading && results.length > 0 && (
          <div className="columns-1 sm:columns-2 md:columns-3 lg:columns-4 gap-4 space-y-4">
            {results.map((item, index) => (
              <MediaCard
                key={`${item.id}-${index}`}
                item={item}
                onClick={setSelectedImage}
              />
            ))}
          </div>
        )}

        {/* Empty State */}
        {!hasSearched && !isLoading && (
          <div className="text-center mt-12 fade-in">
            <div className="max-w-4xl mx-auto">
              {/* Image Slideshow */}
              <div className="relative h-80 mb-8 rounded-3xl overflow-hidden shadow-2xl">
                {sampleImages.map((img, index) => (
                  <div
                    key={index}
                    className="absolute inset-0 transition-opacity duration-1000"
                    style={{
                      opacity: currentSlide === index ? 1 : 0,
                      backgroundImage: `url(${img})`,
                      backgroundSize: 'cover',
                      backgroundPosition: 'center'
                    }}
                  >
                    <div className="absolute inset-0 bg-gradient-to-t from-black/50 to-transparent"></div>
                  </div>
                ))}
                <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 flex gap-2">
                  {sampleImages.map((_, index) => (
                    <button
                      key={index}
                      onClick={() => setCurrentSlide(index)}
                      className={`w-2 h-2 rounded-full transition-all ${currentSlide === index ? 'bg-white w-8' : 'bg-white/50'
                        }`}
                    />
                  ))}
                </div>
              </div>

              <h3 className="text-2xl font-bold text-gray-800 mb-3">Discover Amazing Stock Photos</h3>
              <p className="text-gray-600 mb-6 max-w-xl mx-auto">
                Search across multiple platforms instantly. Find the perfect image for your project.
              </p>

              <div className="flex flex-wrap justify-center gap-2 mb-8">
                {['Nature', 'Business', 'Technology', 'Food', 'Travel', 'Architecture', 'People', 'Animals'].map((suggestion) => (
                  <button
                    key={suggestion}
                    onClick={() => handleSearch(suggestion.toLowerCase())}
                    className="px-4 py-2 bg-white border-2 border-purple-200 text-purple-700 rounded-full text-sm font-medium hover:bg-gradient-to-r hover:from-blue-600 hover:to-purple-600 hover:text-white hover:border-transparent hover:shadow-lg transform hover:-translate-y-0.5 transition-all"
                  >
                    {suggestion}
                  </button>
                ))}
              </div>

              {/* Stats */}
              <div className="grid grid-cols-3 gap-4 max-w-2xl mx-auto">
                <div className="glass-effect rounded-xl p-4">
                  <p className="text-2xl font-bold text-purple-600">3</p>
                  <p className="text-xs text-gray-600">Platforms</p>
                </div>
                <div className="glass-effect rounded-xl p-4">
                  <p className="text-2xl font-bold text-blue-600">1000s</p>
                  <p className="text-xs text-gray-600">Images</p>
                </div>
                <div className="glass-effect rounded-xl p-4">
                  <p className="text-2xl font-bold text-pink-600">Free</p>
                  <p className="text-xs text-gray-600">To Use</p>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Footer */}
        <footer className="mt-16 text-center text-gray-500 text-sm fade-in">
          <p>Made with ❤️ using AI • Searching Pexels, Pixabay & Unsplash</p>
        </footer>
      </div>

      {/* Image Modal */}
      {selectedImage && (
        <ImageModal item={selectedImage} onClose={() => setSelectedImage(null)} />
      )}
    </div>
  );
}

export default App;
