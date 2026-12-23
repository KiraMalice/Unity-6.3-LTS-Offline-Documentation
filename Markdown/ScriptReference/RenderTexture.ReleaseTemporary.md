---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture.ReleaseTemporary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture.ReleaseTemporary.html"
source_sha256: a723f4149dd952b33496d5fb36c3478662f641928a36df42ba5ed6281c3b72ce
---

# [RenderTexture](RenderTexture.md).ReleaseTemporary

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public static void ReleaseTemporary(RenderTexture temp);
```

### Description

Release a temporary texture allocated with [GetTemporary](RenderTexture.GetTemporary.md).

Later calls to [GetTemporary](RenderTexture.GetTemporary.md) will reuse the RenderTexture created earlier if possible.
When no one has requested the temporary RenderTexture for a few frames it will be destroyed.  
  
Additional resources: [GetTemporary](RenderTexture.GetTemporary.md) function.
