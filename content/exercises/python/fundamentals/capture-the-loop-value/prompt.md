`make_senders(['email', 'sms'])` should return one function per channel, and calling each with no arguments says where it sent.
Right now every sender reports the last channel.

`[s() for s in make_senders(['email', 'sms'])]` should be `['sent via email', 'sent via sms']`.
