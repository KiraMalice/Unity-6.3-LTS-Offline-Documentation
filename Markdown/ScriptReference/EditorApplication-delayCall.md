---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-delayCall.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-delayCall.html"
source_sha256: 589444538bc9a69175eb36a72c5491d8d58d375f98218e66a4253f51d83f14a9
---

# [EditorApplication](EditorApplication.md).delayCall

## Declaration

```csharp
public static EditorApplication.CallbackFunction delayCall;
```

### Description

Delegate which is called once after all inspectors update.

Add functions to this delegate in order to delay their execution until after inspectors have updated. Each function is only executed once after it is added.
Additional resources: [EditorApplication.update](EditorApplication-update.md)
