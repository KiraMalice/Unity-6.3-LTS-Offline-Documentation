---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/tvOS.Remote-touchesEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/tvOS.Remote-touchesEnabled.html"
source_sha256: eb2a0b3b34ca699218e942e08e395140764f37f394b731266a9e22fe690e7331
---

# [Remote](tvOS.Remote.md).touchesEnabled

## Declaration

```csharp
public static bool touchesEnabled;
```

### Description

Disables Apple TV Remote touch propagation to Unity [Input.touches](Input-touches.md) API.

Useful for third-party frameworks, which ignore `Touch.type == Indirect`. The default setting is false.
