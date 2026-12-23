Without a scheme, `urlparse` puts the whole thing in the path, so the scheme has to be added before parsing.
The parts come back as `scheme`, `netloc` and `path`, and rebuilding from only those three is what drops the query and fragment.
