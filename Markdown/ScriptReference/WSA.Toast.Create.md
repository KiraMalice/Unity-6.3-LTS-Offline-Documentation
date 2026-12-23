---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Toast.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Toast.Create.html"
source_sha256: f2bc5f8166e9f9f8840ea07d84e577273c904480172ec63d5e48d1bb4fbe480d
---

# [Toast](WSA.Toast.md).Create

## Declaration

```csharp
public static WSA.Toast Create(string xml);
```

## Declaration

```csharp
public static WSA.Toast Create(string image,
string text);
```

### Parameters

| Parameter | Description |
| --- | --- |
| xml | XML document with tile data. |
| image | Uri to image to show on a toast, can be empty, in that case text-only notification will be shown. |
| text | A text to display on a toast notification. |

### Returns

**Toast**
A toast object for further work with created notification or null, if creation of toast failed.

### Description

Create toast notification.

Toast notification is created by providing XML document with it's data.
A second variant is a convenience method to show simple toast with text, optionally with image on it.
