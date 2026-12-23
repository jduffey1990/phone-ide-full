`errorMessage`: try { await action(); return 'ok'; } catch (error) { return error instanceof Error ? error.message : String(error); }
