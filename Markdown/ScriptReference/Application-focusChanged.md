---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-focusChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-focusChanged.html"
source_sha256: 10eff6f38e430c5f6cbcd76042664d2380f23560812f56d925cd6aa3eecd0205
---

# [Application](Application.md).focusChanged

## Declaration

```csharp

```

### Description

Defines the delegate to use to register for events in which the focus gained or lost.

This delegate allows you to receive focus change events when implementing code that does not use the MonoBehviour namespace.  
  
**Note**: When using this delegate to register for focus changed events in code that uses the MonoBehviour namespace you will also receive events from the [MonoBehaviour.OnApplicationFocus](MonoBehaviour.OnApplicationFocus.md) method if you have implemented it.
