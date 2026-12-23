---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.IAccessibilityNotificationDispatcher.SendAnnouncement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.IAccessibilityNotificationDispatcher.SendAnnouncement.html"
source_sha256: 4b083a2d31e43d55d1dc910d5a8a6f6526ff4b5efb796dd4feb14452f034d501
---

# [IAccessibilityNotificationDispatcher](Accessibility.IAccessibilityNotificationDispatcher.md).SendAnnouncement

## Declaration

```csharp
public void SendAnnouncement(string announcement);
```

### Parameters

| Parameter | Description |
| --- | --- |
| announcement | The announcement text that the screen reader should read. |

### Description

Requests the screen reader to convey an announcement.

Call this method to provide the user with information about events that do not update the application's
user interface, that update it only briefly, or that are not directly related to the user's current
focus. For example, to announce the completion of a background process, such as a file download.
  
  
The announcement is interrupted if the user focuses on another accessibility node before the screen
reader finishes reading it.
  
  
**Note**: On iOS, this method has no effect if called from a button's callback.
