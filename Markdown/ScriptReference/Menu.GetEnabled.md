---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Menu.GetEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Menu.GetEnabled.html"
source_sha256: 3bfc0bb40481b4b56686256dbb7012f4827703da1e2adc99e40da5bfb2013d80
---

# [Menu](Menu.md).GetEnabled

## Declaration

```csharp
public static bool GetEnabled(string menuPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| menuPath | A slash-delimited path to the item's position in the menu. For example, "Scene/Place on Surface". |

### Returns

**bool**
True if the menu item is enabled. False otherwise.

### Description

Gets the enabled status of a menu item.
