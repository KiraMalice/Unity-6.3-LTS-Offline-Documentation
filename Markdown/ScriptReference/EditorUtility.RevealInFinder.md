---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.RevealInFinder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.RevealInFinder.html"
source_sha256: e773b990bb471c0099b6647d2173d99b39b385194df8d3dc5b93c08e8821c5a3
---

# [EditorUtility](EditorUtility.md).RevealInFinder

## Declaration

```csharp
public static void RevealInFinder(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path of the file to reveal. This parameter is relative to the project directory. For example, "Assets/foo.txt" highlights the Assets directory when Finder opens. |

### Description

Opens a Finder window (macOS) or File Explorer window (Microsoft Windows) and points it to the specified file.
