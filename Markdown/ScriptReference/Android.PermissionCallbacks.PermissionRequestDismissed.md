---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.PermissionCallbacks.PermissionRequestDismissed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.PermissionCallbacks.PermissionRequestDismissed.html"
source_sha256: 2e55097798f3b3e3cd3f7cb15799cf7d7da0d1ce9757dfb9f55bcca1a553d14d
---

# [PermissionCallbacks](Android.PermissionCallbacks.md).PermissionRequestDismissed

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Permission name. |

### Description

Triggered when the user dismisses the permission request without explicitly choosing any option.

If you do not subscribe to this event, Unity triggers [PermissionCallbacks.PermissionDenied](Android.PermissionCallbacks.PermissionDenied.md) as a fallback.
