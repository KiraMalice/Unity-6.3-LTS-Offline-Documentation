---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/tvOS.Remote-reportAbsoluteDpadValues.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/tvOS.Remote-reportAbsoluteDpadValues.html"
source_sha256: c63bcfe35956900b7a31a4fed52d475026c4cf53714e9f0fec25370efd4bf79f
---

# [Remote](tvOS.Remote.md).reportAbsoluteDpadValues

## Declaration

```csharp
public static bool reportAbsoluteDpadValues;
```

### Description

Configures how touches are mapped to analog joystick axes in relative or absolute values.

When set to true, touching the far right of the remote touch area will return +1 on the horizontal axis and touching the far left will return -1. The same applies for touches on the vertical axis. When this property is set to false, the user needs to swipe instead of touching specific areas of the remote to generate horizontal or vertical input. The default setting is false.
