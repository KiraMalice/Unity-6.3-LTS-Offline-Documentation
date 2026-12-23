---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetTextMetaDataPathFromAssetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetTextMetaDataPathFromAssetPath.html"
source_sha256: 725411b752fa204ce527407af49e1bd4d167800db446713f764b25a68fc0bde5
---

**Removed**

# [AssetDatabase](AssetDatabase.md).GetTextMetaDataPathFromAssetPath

## Declaration

```csharp
Obsolete 


public static string GetTextMetaDataPathFromAssetPath(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Project relative path to the asset. |

### Returns

**string**
The path to the .meta text file or empty string if the file does not exist.

### Description

Gets the path to the text .meta file associated with an asset.
