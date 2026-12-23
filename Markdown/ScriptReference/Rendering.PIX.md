---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.PIX.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.PIX.html"
source_sha256: 6a568afd953298641767a027bbf143d1df63ebbf4982bc99afd1db3d8780cc10
---

# PIX

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides an interface to control GPU frame capture in Microsoft's PIX software.

### Static Methods

| Method | Description |
| --- | --- |
| [BeginGPUCapture](Rendering.PIX.BeginGPUCapture.md) | Begins a GPU frame capture in PIX. If not running via PIX, or as a development build, then it has no effect. |
| [EndGPUCapture](Rendering.PIX.EndGPUCapture.md) | Ends the current GPU frame capture in PIX. If not running via PIX, or as a development build, then it has no effect. |
| [IsAttached](Rendering.PIX.IsAttached.md) | Returns true if running via PIX and in a development build. |
