import React, { useState } from 'react';
import VideoPlayer from './VideoPlayer';


const MediaModal = ({ item, onClose }) => {
    const [selectedFormat, setSelectedFormat] = useState('jpg');
    const [selectedQuality, setSelectedQuality] = useState('original');
    const [downloading, setDownloading] = useState(false);

    // Render different players based on media type
    if (item.media_type === 'video') {
        return (
            <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-sm animate-fadeIn" onClick={onClose}>
                <div className="relative max-w-6xl w-full bg-white rounded-2xl shadow-2xl overflow-hidden p-6" onClick={(e) => e.stopPropagation()}>
                    <VideoPlayer item={item} onClose={onClose} />
                </div>
            </div>
        );
    }



    // Image modal (original functionality)
    const handleDownload = async () => {
        setDownloading(true);
        try {
            // Fetch the image
            const response = await fetch(item.thumbnail_url);
            const blob = await response.blob();

            // Create download link
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `${item.title.replace(/[^a-z0-9]/gi, '_')}_${selectedQuality}.${selectedFormat}`;
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            document.body.removeChild(a);
        } catch (error) {
            console.error('Download failed:', error);
            alert('Download failed. Please try again.');
        } finally {
            setDownloading(false);
        }
    };

    const copyUrl = () => {
        navigator.clipboard.writeText(item.url);
        alert('URL copied to clipboard!');
    };

    return (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-2 sm:p-4 bg-black/80 backdrop-blur-sm animate-fadeIn" onClick={onClose}>
            <div className="relative max-w-6xl w-full max-h-[95vh] sm:max-h-[90vh] bg-white rounded-xl sm:rounded-2xl shadow-2xl overflow-hidden" onClick={(e) => e.stopPropagation()}>
                {/* Close button - larger on mobile */}
                <button
                    onClick={onClose}
                    className="absolute top-2 right-2 sm:top-4 sm:right-4 z-10 p-3 sm:p-2 bg-white/90 rounded-full shadow-lg hover:bg-white transition-colors touch-manipulation"
                >
                    <svg className="w-6 h-6 sm:w-6 sm:h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                    </svg>
                </button>

                <div className="grid md:grid-cols-2 gap-4 sm:gap-6 p-3 sm:p-6 overflow-y-auto max-h-[95vh] sm:max-h-[90vh]">
                    {/* Image preview */}
                    <div className="flex items-center justify-center bg-gray-100 rounded-lg sm:rounded-xl overflow-hidden">
                        <img
                            src={item.thumbnail_url}
                            alt={item.title}
                            className="max-w-full max-h-[40vh] sm:max-h-[70vh] object-contain"
                        />
                    </div>

                    {/* Details and download options */}
                    <div className="flex flex-col gap-4 sm:gap-6">
                        <div>
                            <h2 className="text-xl sm:text-2xl font-bold text-gray-900 mb-2">{item.title}</h2>
                            <div className="flex items-center gap-2 flex-wrap">
                                <span className="px-3 py-1.5 bg-gradient-to-r from-blue-600 to-purple-600 text-white text-xs sm:text-sm rounded-full">
                                    {item.source}
                                </span>
                                <span className="px-3 py-1.5 bg-gray-200 text-gray-700 text-xs sm:text-sm rounded-full">
                                    {item.media_type}
                                </span>
                            </div>
                        </div>

                        {/* Download options */}
                        <div className="space-y-4">
                            <div>
                                <label className="block text-sm font-semibold text-gray-700 mb-2">Format</label>
                                <div className="grid grid-cols-3 gap-2">
                                    {['jpg', 'png', 'webp'].map((format) => (
                                        <button
                                            key={format}
                                            onClick={() => setSelectedFormat(format)}
                                            className={`px-3 py-3 sm:px-4 sm:py-2 rounded-lg font-medium transition-all touch-manipulation ${selectedFormat === format
                                                ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white shadow-lg'
                                                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                                                }`}
                                        >
                                            {format.toUpperCase()}
                                        </button>
                                    ))}
                                </div>
                            </div>

                            <div>
                                <label className="block text-sm font-semibold text-gray-700 mb-2">Quality</label>
                                <div className="grid grid-cols-2 gap-2">
                                    {['original', 'high', 'medium', 'low'].map((quality) => (
                                        <button
                                            key={quality}
                                            onClick={() => setSelectedQuality(quality)}
                                            className={`px-3 py-3 sm:px-4 sm:py-2 rounded-lg font-medium transition-all touch-manipulation ${selectedQuality === quality
                                                ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white shadow-lg'
                                                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                                                }`}
                                        >
                                            {quality.charAt(0).toUpperCase() + quality.slice(1)}
                                        </button>
                                    ))}
                                </div>
                            </div>

                            <button
                                onClick={handleDownload}
                                disabled={downloading}
                                className="w-full btn-primary flex items-center justify-center gap-2 py-4 sm:py-3 text-base sm:text-sm touch-manipulation"
                            >
                                {downloading ? (
                                    <>
                                        <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
                                            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none"></circle>
                                            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                                        </svg>
                                        Downloading...
                                    </>
                                ) : (
                                    <>
                                        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                                        </svg>
                                        Download {selectedFormat.toUpperCase()} ({selectedQuality})
                                    </>
                                )}
                            </button>

                            <div className="grid grid-cols-2 gap-2">
                                <button onClick={copyUrl} className="btn-secondary flex items-center justify-center gap-2 py-3 sm:py-2 text-sm touch-manipulation">
                                    <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z" />
                                    </svg>
                                    <span className="hidden sm:inline">Copy URL</span>
                                    <span className="sm:hidden">Copy</span>
                                </button>
                                <a
                                    href={item.url}
                                    target="_blank"
                                    rel="noopener noreferrer"
                                    className="btn-secondary flex items-center justify-center gap-2 py-3 sm:py-2 text-sm touch-manipulation"
                                >
                                    <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                                    </svg>
                                    <span className="hidden sm:inline">Open Source</span>
                                    <span className="sm:hidden">Source</span>
                                </a>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default MediaModal;
