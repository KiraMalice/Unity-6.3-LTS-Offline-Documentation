---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.IAccessibilityNotificationDispatcher.SendScreenChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.IAccessibilityNotificationDispatcher.SendScreenChanged.html"
source_sha256: 179bc1bd53eef0262eb9d235f93e73f02f4e4c4a34dfe7709c628f8b3d067534
---

# [IAccessibilityNotificationDispatcher](Accessibility.IAccessibilityNotificationDispatcher.md).SendScreenChanged

## Declaration

```csharp
public void SendScreenChanged(Accessibility.AccessibilityNode nodeToFocus);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nodeToFocus | An optional node to be focused by the screen reader after processing the notification. If a node is not provided, the screen reader focuses on the first active node in the accessibility hierarchy. |

### Description

Notifies the screen reader that the screen changed considerably and optionally requests it to move its
focus to a given accessibility node.

Call this method to notify the screen reader of major changes to the user interface. For example, when
a view appears that occupies a major portion of the screen, or when an automatic refresh updates the
entire content of the screen.
  
  
Calling this method prompts the screen reader to invalidate its cache of the accessibility hierarchy.
  
  
**Note**: On Windows and macOS, duplicate calls with the same argument are ignored by the screen reader.
