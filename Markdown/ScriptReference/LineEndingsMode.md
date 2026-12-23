---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LineEndingsMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LineEndingsMode.html"
source_sha256: 4581ce265d4f58a5e85263c47b4c6e4035a3056d6afb48503a1855de887d046a
---

# LineEndingsMode

enumeration

## Declaration

```csharp

```

### Description

Defines the type of line endings used when creating new C# files from within the editor.

### Properties

| Property | Description |
| --- | --- |
| [OSNative](LineEndingsMode.OSNative.md) | File endings are the default for the active platform. On Windows, this is a carriage return character followed by linefeed character (\r\n). On macOS or Linux, this is a single linefeed characater (\n). |
| [Unix](LineEndingsMode.Unix.md) | Lines are terminated with a newline character. Also referred to as linefeed, or LF. |
| [Windows](LineEndingsMode.Windows.md) | Lines are terminated with carriage return and newline characters. Also referred to as CR/LF or `\r\n`. |
