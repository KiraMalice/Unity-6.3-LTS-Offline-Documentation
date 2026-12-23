---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter.ExtractTextures.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter.ExtractTextures.html"
source_sha256: 8fe39285d17c9fbea21b82b5be4e62cd471114cb8c48c236e39bee5782fa7214
---

# [ModelImporter](ModelImporter.md).ExtractTextures

## Declaration

```csharp
public bool ExtractTextures(string folderPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| folderPath | The directory where the textures will be extracted. |

### Returns

**bool**
Returns true if the textures are extracted successfully, otherwise false.

### Description

Extracts the embedded textures from a model file (such as FBX or SketchUp).

Throws **ArgumentException** if the folder path is *null* or empty.
