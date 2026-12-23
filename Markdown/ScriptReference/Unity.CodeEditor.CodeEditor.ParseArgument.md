---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.CodeEditor.ParseArgument.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.CodeEditor.ParseArgument.html"
source_sha256: 23288515d2e95d2c076ba99731c3f5b9c81b66bcc1e7e829c7d7491997086f75
---

# [CodeEditor](Unity.CodeEditor.CodeEditor.md).ParseArgument

## Declaration

```csharp
public static string ParseArgument(string arguments,
string path,
int line,
int column);
```

### Parameters

| Parameter | Description |
| --- | --- |
| arguments | The string that contains the template arguments to parse. |
| path | The file path to open. |
| line | The Line number to place the cursor. |
| column | The column number that represents where on the line to place the cursor. |

### Returns

**string**
Returns the `arguments` parameter with replacements based on the values passed in to the method.

### Description

Parse a string using the rules defined under [External Tools](../Manual/preferences-external-tools.md).
