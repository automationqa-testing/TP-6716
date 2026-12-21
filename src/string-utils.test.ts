import { describe, it, expect } from 'vitest';
import { toUpperCase, toLowerCase, reverse, isPalindrome } from './string-utils';

describe('string-utils', () => {
  it('converts to uppercase', () => {
    expect(toUpperCase('hello')).toBe('HELLO');
  });

  it('converts to lowercase', () => {
    expect(toLowerCase('WORLD')).toBe('world');
  });

  it('reverses a string', () => {
    expect(reverse('abc')).toBe('cba');
  });

  it('detects palindrome', () => {
    expect(isPalindrome('racecar')).toBe(true);
    expect(isPalindrome('hello')).toBe(false);
  });
});
