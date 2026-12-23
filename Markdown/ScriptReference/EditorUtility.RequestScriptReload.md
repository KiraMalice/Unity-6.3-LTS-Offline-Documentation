---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.RequestScriptReload.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.RequestScriptReload.html"
source_sha256: 5a383564551bc8c78e8b67483db3a969a48f98aaa13380c0464d580c0b85e4d6
---

# [EditorUtility](EditorUtility.md).RequestScriptReload

## Declaration

```csharp
public static void RequestScriptReload();
```

### Description

The Unity Editor reloads script assemblies asynchronously on the next frame. This resets the state of all the scripts, but Unity does not compile any code that has changed since the previous compilation.
