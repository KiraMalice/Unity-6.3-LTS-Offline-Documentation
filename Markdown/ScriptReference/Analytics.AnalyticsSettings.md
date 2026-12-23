---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Analytics.AnalyticsSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Analytics.AnalyticsSettings.html"
source_sha256: e91bc5858cf8f8c4541efeaa3c9f140dc551913b1e60f5a882f4067909e9b474
---

# AnalyticsSettings

class in
UnityEditor.Analytics

## Declaration

```csharp

```

### Description

Editor API for the Unity Services editor feature. Normally Analytics is enabled from the Services window, but if writing your own editor extension, this API can be used.

### Static Properties

| Property | Description |
| --- | --- |
| [configUrl](Analytics.AnalyticsSettings-configUrl.md) | Set the Analytics config end point. |
| [dashboardUrl](Analytics.AnalyticsSettings-dashboardUrl.md) | Get the Analytics dashboard endpoint. |
| [deviceStatsEnabledInBuild](Analytics.AnalyticsSettings-deviceStatsEnabledInBuild.md) | Reports whether device stats are enabled at runtime. |
| [enabled](Analytics.AnalyticsSettings-enabled.md) | If set to true, this Boolean field enables the Analytics feature in Unity. It disables the feature if it is set to false. |
| [eventUrl](Analytics.AnalyticsSettings-eventUrl.md) | Set the Analytics event end point. |
| [initializeOnStartup](Analytics.AnalyticsSettings-initializeOnStartup.md) | Controls whether Unity initializes Analytics immediately on startup. |
| [testMode](Analytics.AnalyticsSettings-testMode.md) | Set to true for testing Analytics integration only within the Editor. |

### Events

| Event | Description |
| --- | --- |
| [OnRequireInBuildHandler](Analytics.AnalyticsSettings.OnRequireInBuildHandler.md) | Dispatches whenever a platform build starts. Use this event to enable Analytics in a platform build. |

### Delegates

| Delegate | Description |
| --- | --- |
| [RequireInBuildDelegate](Analytics.AnalyticsSettings.RequireInBuildDelegate.md) | Defines the delegate signature to handle AnalyticsSettings.RequireInBuildDelegate events. |
