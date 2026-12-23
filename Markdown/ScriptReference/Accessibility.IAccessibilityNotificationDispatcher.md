---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.IAccessibilityNotificationDispatcher.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.IAccessibilityNotificationDispatcher.html"
source_sha256: 6bf07fb225fa568b68b49e3c739d3a8dd26b41b3ba93acefeb7faa49a08798ae
---

# IAccessibilityNotificationDispatcher

interface in
UnityEngine.Accessibility

## Declaration

```csharp

```

### Description

Sends accessibility notifications to the screen reader.

This interface is implemented by [AssistiveSupport.notificationDispatcher](Accessibility.AssistiveSupport-notificationDispatcher.md). Use it to send
notifications to the screen reader about important events that occur in your application.
  
  
**Note**: Sending the same notification type multiple times in quick succession might result in the screen reader
skipping some of the notifications.

### Public Methods

| Method | Description |
| --- | --- |
| [SendAnnouncement](Accessibility.IAccessibilityNotificationDispatcher.SendAnnouncement.md) | Requests the screen reader to convey an announcement. |
| [SendLayoutChanged](Accessibility.IAccessibilityNotificationDispatcher.SendLayoutChanged.md) | Notifies the screen reader that the layout of the screen changed and optionally requests it to move its focus to a given accessibility node. |
| [SendPageScrolledAnnouncement](Accessibility.IAccessibilityNotificationDispatcher.SendPageScrolledAnnouncement.md) | Notifies the screen reader that a scrolling action completed and optionally requests it to move its focus to a given accessibility node. |
| [SendScreenChanged](Accessibility.IAccessibilityNotificationDispatcher.SendScreenChanged.md) | Notifies the screen reader that the screen changed considerably and optionally requests it to move its focus to a given accessibility node. |
