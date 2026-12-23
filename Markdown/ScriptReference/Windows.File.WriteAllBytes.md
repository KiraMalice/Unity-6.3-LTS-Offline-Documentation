---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.File.WriteAllBytes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.File.WriteAllBytes.html"
source_sha256: 7970da4f320d34c6c233f2cdba01fcdae7bb7ccc980911f5916ffe71bc13d5bc
---

# [File](Windows.File.md).WriteAllBytes

## Declaration

```csharp
public static void WriteAllBytes(string path,
byte[] bytes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The file to write to. |
| bytes | The bytes to write to the file. |

### Description

Creates a new file, writes the specified byte array to the file, and then closes the file. If the target file already exists, it is overwritten.
