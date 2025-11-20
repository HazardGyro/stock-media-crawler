import React from 'react';

const LoadingSkeleton = () => {
    return (
        <div className="columns-1 sm:columns-2 md:columns-3 lg:columns-4 gap-4 space-y-4">
            {[...Array(12)].map((_, i) => (
                <div key={i} className="break-inside-avoid mb-4 rounded-xl overflow-hidden shadow-lg bg-white">
                    <div className="shimmer h-64 w-full"></div>
                    <div className="p-4 space-y-2">
                        <div className="shimmer h-4 w-3/4 rounded"></div>
                        <div className="shimmer h-3 w-1/2 rounded"></div>
                    </div>
                </div>
            ))}
        </div>
    );
};

export default LoadingSkeleton;
