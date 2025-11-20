import React, { useState, useEffect } from 'react';

const ProgressBar = ({ isActive }) => {
    const [progress, setProgress] = useState(0);
    const [completedStages, setCompletedStages] = useState(new Set());
    const [activeStage, setActiveStage] = useState(0);

    const stages = [
        { name: 'Searching Pexels', emoji: '📸', avgDuration: 0.8 },
        { name: 'Searching Pixabay', emoji: '🎨', avgDuration: 1.2 },
        { name: 'Searching Unsplash', emoji: '🌅', avgDuration: 1.0 }
    ];

    // Estimated total duration (all run concurrently, so use the longest)
    const estimatedDuration = Math.max(...stages.map(s => s.avgDuration)) + 0.5; // Add buffer for processing

    useEffect(() => {
        if (!isActive) {
            setProgress(0);
            setCompletedStages(new Set());
            setActiveStage(0);
            return;
        }

        const startTime = Date.now();

        // Simulate concurrent API calls with randomized completion times
        const completionTimes = stages.map((stage, index) => {
            // Add some randomness to make it feel realistic (±20%)
            const variance = 0.8 + Math.random() * 0.4;
            return stage.avgDuration * variance * 1000; // Convert to ms
        });

        // Sort to find which completes when
        const completionOrder = completionTimes
            .map((time, index) => ({ index, time }))
            .sort((a, b) => a.time - b.time);

        // Set timers for each stage completion
        const timers = completionOrder.map(({ index, time }) => {
            return setTimeout(() => {
                setCompletedStages(prev => new Set([...prev, index]));
            }, time);
        });

        // Progress animation
        const progressInterval = setInterval(() => {
            const elapsed = (Date.now() - startTime) / 1000;

            // Smooth progress curve (fast start, slow end)
            const rawProgress = Math.min(elapsed / estimatedDuration, 1);
            const smoothProgress = 1 - Math.pow(1 - rawProgress, 2); // Ease-out curve
            setProgress(smoothProgress * 100);

            // Update active stage (show the next one to complete)
            const nextToComplete = completionOrder.find(
                ({ index }) => !completedStages.has(index)
            );
            if (nextToComplete) {
                setActiveStage(nextToComplete.index);
            }

            // Complete at 100%
            if (elapsed >= estimatedDuration) {
                clearInterval(progressInterval);
                setProgress(100);
                setCompletedStages(new Set([0, 1, 2]));
            }
        }, 50);

        return () => {
            clearInterval(progressInterval);
            timers.forEach(timer => clearTimeout(timer));
        };
    }, [isActive]);

    if (!isActive) return null;

    const completedCount = completedStages.size;
    const currentStage = completedCount < stages.length ? stages[activeStage] : stages[stages.length - 1];
    const stageText = completedCount === stages.length
        ? 'Finalizing results...'
        : currentStage.name;

    return (
        <div className="w-full max-w-3xl mx-auto mb-8 fade-in">
            <div className="glass-effect rounded-2xl p-6 shadow-xl">
                <div className="flex items-center justify-between mb-4">
                    <div className="flex items-center gap-3">
                        <div className="relative">
                            <div className="w-10 h-10 rounded-full bg-gradient-to-r from-blue-600 to-purple-600 flex items-center justify-center animate-pulse">
                                <span className="text-xl">
                                    {completedCount === stages.length ? '✨' : currentStage.emoji}
                                </span>
                            </div>
                            <div className="absolute -top-1 -right-1 w-4 h-4 bg-green-500 rounded-full border-2 border-white animate-ping"></div>
                        </div>
                        <div>
                            <p className="text-sm font-semibold text-gray-700">
                                {stageText}
                            </p>
                            <p className="text-xs text-gray-500">
                                {completedCount} of {stages.length} sources complete
                            </p>
                        </div>
                    </div>
                    <div className="text-right">
                        <p className="text-2xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-purple-600">
                            {Math.round(progress)}%
                        </p>
                        <p className="text-xs text-gray-500">complete</p>
                    </div>
                </div>

                <div className="relative h-3 bg-gray-200 rounded-full overflow-hidden">
                    <div
                        className="absolute inset-y-0 left-0 bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 rounded-full transition-all duration-200 ease-out"
                        style={{ width: `${progress}%` }}
                    >
                        <div className="absolute inset-0 bg-white/30 animate-pulse"></div>
                    </div>
                </div>

                <div className="mt-4 flex justify-between items-center gap-2">
                    {stages.map((stage, index) => {
                        const isCompleted = completedStages.has(index);
                        const isActive = !isCompleted && index === activeStage;

                        return (
                            <div key={index} className="flex flex-col items-center flex-1">
                                <div
                                    className={`w-8 h-8 rounded-full flex items-center justify-center text-sm transition-all duration-300 ${isCompleted
                                            ? 'bg-green-500 text-white scale-95'
                                            : isActive
                                                ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white scale-110 shadow-lg'
                                                : 'bg-gray-200 text-gray-400'
                                        }`}
                                >
                                    {isCompleted ? (
                                        <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                                            <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                                        </svg>
                                    ) : (
                                        <span className={isActive ? 'animate-bounce' : ''}>
                                            {stage.emoji}
                                        </span>
                                    )}
                                </div>
                                <p className={`text-xs mt-1 text-center transition-all duration-300 ${isActive ? 'font-semibold text-purple-600' : 'text-gray-500'
                                    } hidden sm:block max-w-[80px]`}>
                                    {stage.name.replace('Searching ', '')}
                                </p>
                            </div>
                        );
                    })}
                </div>

                {/* Individual source progress indicators */}
                <div className="mt-3 grid grid-cols-3 gap-2">
                    {stages.map((stage, index) => {
                        const isCompleted = completedStages.has(index);
                        const isActive = !isCompleted && index === activeStage;

                        return (
                            <div key={index} className="flex items-center gap-1">
                                <div className={`h-1 flex-1 rounded-full overflow-hidden bg-gray-200`}>
                                    <div
                                        className={`h-full transition-all duration-500 ${isCompleted
                                                ? 'bg-green-500 w-full'
                                                : isActive
                                                    ? 'bg-blue-500 w-3/4 animate-pulse'
                                                    : 'bg-gray-300 w-0'
                                            }`}
                                    />
                                </div>
                                <span className="text-xs text-gray-400">
                                    {isCompleted ? '✓' : isActive ? '...' : ''}
                                </span>
                            </div>
                        );
                    })}
                </div>
            </div>
        </div>
    );
};

export default ProgressBar;
