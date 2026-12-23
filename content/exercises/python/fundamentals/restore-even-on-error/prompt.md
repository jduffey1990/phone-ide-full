`with overridden(settings, 'debug', True):` sets a value for the duration of the block and puts the old value back afterwards.
When the block raises, the old value is never restored, and the setting leaks into everything that runs next.

Restore it however the block ends, and still let the error through.
