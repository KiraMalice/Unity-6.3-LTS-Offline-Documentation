---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LocalKeywordSpace.FindKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LocalKeywordSpace.FindKeyword.html"
source_sha256: d71af69e4576920f82967a95ac3c8ac95bd51a59f111245feb7e62d3c2a508a0
---

# [LocalKeywordSpace](Rendering.LocalKeywordSpace.md).FindKeyword

## Declaration

```csharp
public Rendering.LocalKeyword FindKeyword(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the shader keyword to search for. |

### Returns

**LocalKeyword**
Returns a valid [LocalKeyword](Rendering.LocalKeyword.md) if it's present in the keyword space. Otherwise, returns an invalid [LocalKeyword](Rendering.LocalKeyword.md).

### Description

Searches for a local shader keyword with a given name in the keyword space.

Use this method to efficiently retrieve a local shader keyword with a given name. The resulting keyword's [LocalKeyword.isValid](Rendering.LocalKeyword-isValid.md) property indicates whether the keyword exists in this local keyword space.  
  
Additional resources: [LocalKeyword](Rendering.LocalKeyword.md), [LocalKeyword.isValid](Rendering.LocalKeyword-isValid.md), [Shader.keywordSpace](Shader-keywordSpace.md), [ComputeShader.keywordSpace](ComputeShader-keywordSpace.md).
