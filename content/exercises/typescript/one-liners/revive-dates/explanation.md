`reviveDates`: JSON.parse(text, (key, val) => (key === 'at' ? new Date(val) : val))
