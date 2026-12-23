---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.IAccessibilityNotificationDispatcher.SendPageScrolledAnnouncement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.IAccessibilityNotificationDispatcher.SendPageScrolledAnnouncement.html"
source_sha256: 949a3c27a9df1bc0f27e0bb78b32916bd84a6704ea352803334a095f597bb003
---

# [IAccessibilityNotificationDispatcher](Accessibility.IAccessibilityNotificationDispatcher.md).SendPageScrolledAnnouncement

## Declaration

```csharp
public void SendPageScrolledAnnouncement(string announcement,
Accessibility.AccessibilityNode nodeToFocus);
```

### Parameters

| Parameter | Description |
| --- | --- |
| announcement | Text that describes the new scroll position. For example, `"Tab 3 of 5"` or `"Page 19 of 27"`. This text is read by the screen reader after processing the notification. |
| nodeToFocus | An optional node to be focused by the screen reader after processing the notification. |

### Description

Notifies the screen reader that a scrolling action completed and optionally requests it to move its
focus to a given accessibility node.

Call this method after responding to the [AccessibilityNode.scrolled](Accessibility.AccessibilityNode-scrolled.md) event to provide the
user with information about the contents of the screen after they performed a scroll gesture, and to
update the screen reader focus accordingly. For example, to move it off an accessibility node that may
have been scrolled out of the screen.
  
  
On iOS, if this method is repeatedly called with the same text, the
screen reader indicates to the user that scrolling cannot continue due to a border or boundary.
