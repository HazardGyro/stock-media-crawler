import React from 'react';

const MediaCard = ({ item, onClick }) => {
    return (
        <div
            onClick={() => onClick(item)}
            className="break-inside-avoid mb-4 rounded-xl overflow-hidden shadow-lg hover:shadow-2xl transition-all duration-300 bg-white group cursor-pointer card-hover fade-in"
        >
            <div className="relative overflow-hidden">
                <img
                    src={item.thumbnail_url}
                    alt={item.title}
                    className="w-full h-auto object-cover transform group-hover:scale-110 transition-transform duration-500"
                    loading="lazy"
                />

                {/* Gradient overlay on hover */}
                <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-black/0 to-black/0 opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                    <div className="absolute bottom-0 left-0 right-0 p-4 transform translate-y-2 group-hover:translate-y-0 transition-transform duration-300">
                        <p className="text-white font-semibold text-sm line-clamp-2 mb-2">{item.title}</p>
                        <div className="flex items-center justify-between">
                            <span className="px-2 py-1 bg-white/20 backdrop-blur-sm text-white text-xs rounded-full">
                                {item.source}
                            </span>
                            <button className="px-3 py-1 bg-white text-gray-900 text-xs font-semibold rounded-full hover:bg-gray-100 transition-colors">
                                View & Download
                            </button>
                        </div>
                    </div>
                </div>

                {/* Media type indicator */}
                {item.media_type === 'video' && (
                    <div className="absolute top-3 right-3 bg-black/60 backdrop-blur-sm text-white p-2 rounded-full">
                        <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
                            <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM9.555 7.168A1 1 0 008 8v4a1 1 0 001.555.832l3-2a1 1 0 000-1.664l-3-2z" clipRule="evenodd" />
                        </svg>
                    </div>
                )}

                {/* Quick action buttons (visible on hover) */}
                <div className="absolute top-3 left-3 flex gap-2 opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                    <button
                        onClick={(e) => {
                            e.stopPropagation();
                            navigator.clipboard.writeText(item.url);
                            alert('URL copied!');
                        }}
                        className="p-2 bg-white/90 backdrop-blur-sm rounded-full hover:bg-white transition-colors shadow-lg"
                        title="Copy URL"
                    >
                        <svg className="w-4 h-4 text-gray-700" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z" />
                        </svg>
                    </button>
                </div>
            </div>
        </div>
    );
};

export default MediaCard;
