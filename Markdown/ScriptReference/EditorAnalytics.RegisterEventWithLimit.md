---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorAnalytics.RegisterEventWithLimit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorAnalytics.RegisterEventWithLimit.html"
source_sha256: 9b8be3dbe2a4edd044c036ddba48e3010fd1c31c07ed4bdef7b3a5218e306fc0
---

**Method group is Obsolete**

# [EditorAnalytics](EditorAnalytics.md).RegisterEventWithLimit

## Declaration

```csharp
Obsolete 


public static AnalyticsResult RegisterEventWithLimit(string eventName,
int maxEventPerHour,
int maxItems,
string vendorKey);
```

## Declaration

```csharp
Obsolete 


public static AnalyticsResult RegisterEventWithLimit(string eventName,
int maxEventPerHour,
int maxItems,
string vendorKey,
int ver);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventName | Name of the event. |
| ver | Event version number. |
| maxEventPerHour | Hourly limit for this event name. |
| maxItems | Maximum number of items in this event. |
| vendorKey | Vendor key name. |

### Description

This API is used for registering an Editor Analytics event. Note: This API is for internal use only and is likely change in the future. Do not use in user code.
