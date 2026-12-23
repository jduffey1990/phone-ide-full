`onlyFields`: JSON.stringify(value, fields): an array as the second argument is an allow-list of keys
`redacted`: JSON.stringify(value, (key, val) => (key === 'password' ? undefined : val)): returning undefined drops the property
