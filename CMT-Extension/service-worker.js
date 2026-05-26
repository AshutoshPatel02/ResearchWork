// Service Worker - handles extension lifecycle
console.log('CMT Filter Extension Service Worker started');

chrome.runtime.onInstalled.addListener(() => {
  console.log('Extension installed');
});