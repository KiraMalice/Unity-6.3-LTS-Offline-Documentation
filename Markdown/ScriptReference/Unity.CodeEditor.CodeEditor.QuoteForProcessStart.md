---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.CodeEditor.QuoteForProcessStart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.CodeEditor.QuoteForProcessStart.html"
source_sha256: dc899ac1129a43a96c2cf4653e0d116b91747d9a3e9b7cbfab2e8895fd20fd0e
---

# [CodeEditor](Unity.CodeEditor.CodeEditor.md).QuoteForProcessStart

## Declaration

```csharp
public static string QuoteForProcessStart(string argument);
```

### Description

Quotes a string to pass to Process.Start as a single argument, and appends it to this string builder.

On Windows systems, quote using the Win32 CommandLineToArgvW API scheme. Most Windows applications use this scheme, although there are exceptions (for example, cmd.exe and cscript.exe).  
  
On Unix-based systems, quote using the GLib g\_shell\_parse\_argv function that Mono uses. This function converts the argument string to a native Unix argument list.  
  
Command line shells such as cmd.exe and the POSIX shell may use distinct quotation mechanisms. Do not use the QuoteForProcessStart method to quote arguments for command line shells.  
  
Do not append two quoted arguments to the string builder without putting an unquoted separator between them. Consecutive quotation marks trigger unpredictable behavior in CommandLineToArgvW, and may also trigger undocumented behavior other argument processors.
