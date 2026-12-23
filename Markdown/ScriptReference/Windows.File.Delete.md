---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.File.Delete.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.File.Delete.html"
source_sha256: 44b2e2b64c361ba0609b7a4dc388d882c06a2af489d0bb8087cafec75e13ea6e
---

# [File](Windows.File.md).Delete

## Declaration

```csharp
public static void Delete(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The name of the file to be deleted. |

### Description

Deletes the specified file.

If the specified file doesn't exist, this method does nothing and doesn't throw an exception.  
  
**Note:** This method is available only on the Universal Windows Platform. On other platforms, use the .NET `System.IO.File.Delete` method instead.
