import React from 'react';
import { clsx } from 'clsx';
import { twMerge } from 'tailwind-merge';

export function cn(...inputs) {
    return twMerge(clsx(inputs));
}

export const Card = ({ className, children }) => (
    <div className={cn("bg-surface rounded-xl border border-white/10 p-6 shadow-xl", className)}>
        {children}
    </div>
);

export const Button = ({ className, variant = "primary", ...props }) => {
    const variants = {
        primary: "bg-primary hover:bg-blue-600 text-white",
        secondary: "bg-secondary hover:bg-slate-600 text-white",
        outline: "border border-white/20 hover:bg-white/5 text-white",
        danger: "bg-red-500 hover:bg-red-600 text-white",
    };

    return (
        <button
            className={cn(
                "px-4 py-2 rounded-lg font-medium transition-all active:scale-95 disabled:opacity-50 disabled:cursor-not-allowed",
                variants[variant],
                className
            )}
            {...props}
        />
    );
};

export const Badge = ({ children, variant = "default" }) => {
    const variants = {
        default: "bg-white/10 text-white",
        success: "bg-green-500/20 text-green-400 border border-green-500/30",
        warning: "bg-yellow-500/20 text-yellow-400 border border-yellow-500/30",
        danger: "bg-red-500/20 text-red-400 border border-red-500/30",
    };
    return (
        <span className={cn("px-2 py-1 rounded text-xs font-medium", variants[variant])}>
            {children}
        </span>
    );
};
