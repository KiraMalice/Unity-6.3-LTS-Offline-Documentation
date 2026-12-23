---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Toast.GetTemplate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Toast.GetTemplate.html"
source_sha256: 2723a885472b8e418ea5331bfddf7a207f77a10f51b6fb65f5bee47e9f7418ef
---

# [Toast](WSA.Toast.md).GetTemplate

## Declaration

```csharp
public static string GetTemplate(WSA.ToastTemplate templ);
```

### Parameters

| Parameter | Description |
| --- | --- |
| templ | A template identifier. |

### Returns

**string**
string, which is an empty XML document to be filled and used for toast notification.

### Description

Get template XML for toast notification.

This can be used to retrieve a template for one of the predefined styles for toasts.
