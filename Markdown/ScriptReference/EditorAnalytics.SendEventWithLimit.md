---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorAnalytics.SendEventWithLimit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorAnalytics.SendEventWithLimit.html"
source_sha256: 54cf42bec825fb2fce8119873cc083a12d06e465b9aeafdee15822a287d60b17
---

**Method group is Obsolete**

# [EditorAnalytics](EditorAnalytics.md).SendEventWithLimit

## Declaration

```csharp
Obsolete 


public static AnalyticsResult SendEventWithLimit(string eventName,
object parameters);
```

## Declaration

```csharp
Obsolete 


public static AnalyticsResult SendEventWithLimit(string eventName,
object parameters,
int ver);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventName | Name of the event. |
| parameters | Additional event data. |
| ver | Event version number. |

### Description

This API is used to send an Editor Analytics event. Note: This API is for internal use only and is likely change in the future. Do not use in user code.
