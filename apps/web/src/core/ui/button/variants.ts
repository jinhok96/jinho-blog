import { cva } from 'class-variance-authority';

export const buttonVariants = cva('animated-100', {
  variants: {
    variant: {
      solid: '',
      outline: '',
    },

    color: {
      background: '',
      foreground: '',
      gray: '',
      blue: '',
    },

    size: {
      sm: 'rounded-xl px-2.5 py-2 font-button-14',
      md: 'rounded-xl px-3.5 py-3 font-button-16',
      lg: 'rounded-2xl px-4.5 py-3.5 font-button-20',
    },

    rounded: {
      true: 'rounded-full',
    },

    disableHover: {
      true: '',
      false: '',
    },

    disabled: {
      true: 'pointer-events-none cursor-not-allowed opacity-40',
      false: 'pointer-events-auto cursor-pointer',
    },
  },

  compoundVariants: [
    // Solid variants - base styles
    {
      variant: 'solid',
      color: 'background',
      className: 'text-foreground',
    },
    {
      variant: 'solid',
      color: 'foreground',
      className: 'border border-foreground bg-foreground text-background',
    },
    {
      variant: 'solid',
      color: 'gray',
      className: 'text-foreground-6',
    },
    {
      variant: 'solid',
      color: 'blue',
      className: 'border border-blue-6 bg-blue-6 text-background dark:text-foreground',
    },

    // Solid variants - hover styles (disabled가 아니고 disableHover가 아닐 때만)
    {
      variant: 'solid',
      color: 'background',
      disableHover: false,
      disabled: false,
      className: 'hover:bg-foreground-2',
    },
    {
      variant: 'solid',
      color: 'foreground',
      disableHover: false,
      disabled: false,
      className: 'hover:border-foreground-9 hover:bg-foreground-9',
    },

    {
      variant: 'solid',
      color: 'gray',
      disableHover: false,
      disabled: false,
      className: 'hover:bg-foreground-2',
    },
    {
      variant: 'solid',
      color: 'blue',
      disableHover: false,
      disabled: false,
      className: 'hover:border-blue-5 hover:bg-blue-5',
    },

    // Outline variants - base styles
    {
      variant: 'outline',
      color: 'background',
      className: 'border border-foreground-3 text-foreground',
    },
    {
      variant: 'outline',
      color: 'foreground',
      className: 'border border-foreground text-foreground',
    },
    {
      variant: 'outline',
      color: 'gray',
      className: 'border border-foreground-3 text-foreground-6',
    },
    {
      variant: 'outline',
      color: 'blue',
      className: 'border border-blue-7 text-blue-7 dark:text-blue-7',
    },

    // Outline variants - hover styles (disabled가 아니고 disableHover가 아닐 때만)
    {
      variant: 'outline',
      color: 'background',
      disableHover: false,
      disabled: false,
      className: 'hover:bg-foreground-2',
    },
    {
      variant: 'outline',
      color: 'foreground',
      disableHover: false,
      disabled: false,
      className: 'hover:bg-foreground-2',
    },
    {
      variant: 'outline',
      color: 'gray',
      disableHover: false,
      disabled: false,
      className: 'hover:bg-foreground-2',
    },
    {
      variant: 'outline',
      color: 'blue',
      disableHover: false,
      disabled: false,
      className: 'hover:bg-blue-1',
    },
  ],

  defaultVariants: {
    variant: 'solid',
    disabled: false,
    disableHover: false,
  },
});
