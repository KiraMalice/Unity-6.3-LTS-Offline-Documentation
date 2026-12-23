---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityHierarchy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityHierarchy.html"
source_sha256: ddbc42ff61b1a58578a77b5df9380ea30e75e111aa0ed7a2fa792c0414e111e5
---

# AccessibilityHierarchy

class in
UnityEngine.Accessibility

/

Implemented in:[UnityEngine.AccessibilityModule](UnityEngine.AccessibilityModule.md)

## Declaration

```csharp

```

### Description

The hierarchy data model that the screen reader uses to navigate and interact with a Unity application.

For a screen reader to navigate an application, it must receive information like what the accessible elements
are, where they are placed on the screen, what role they have, and how the user can interact with them. This
information needs to be organized in a hierarchy of data structures called the `AccessibilityHierarchy`.
  
  
The accessibility hierarchy operates independently of the UI hierarchy. You can use these APIs with any UI
system and even with non-UI elements, such as elements that are part of your game.
  
  
The data structures that form the accessibility hierarchy are called [AccessibilityNode](Accessibility.AccessibilityNode.md)s. Each node
represents a visual element that needs to be accessible to the screen reader. A node can have zero or more
[AccessibilityNode.children](Accessibility.AccessibilityNode-children.md) and one [AccessibilityNode.parent](Accessibility.AccessibilityNode-parent.md).
[AccessibilityHierarchy.rootNodes](Accessibility.AccessibilityHierarchy-rootNodes.md) are the top-level nodes in the hierarchy, having no parent.
  
  
Users can navigate the accessibility hierarchy sequentially by moving the screen reader focus from one node to
another. Some screen readers follow a depth-first traversal order, navigating to a node's children before moving
to its siblings, while others navigate based on the position of the nodes on the screen (given by their
[AccessibilityNode.frame](Accessibility.AccessibilityNode-frame.md)).
  
  
To enable the screen reader to navigate an accessibility hierarchy, you must assign the hierarchy to
[AssistiveSupport.activeHierarchy](Accessibility.AssistiveSupport-activeHierarchy.md) to activate it. To manage system resources efficiently, Unity
does not save the active hierarchy while the screen reader is off. You must activate the hierarchy each time the
screen reader is turned on (see [AssistiveSupport.screenReaderStatusChanged](Accessibility.AssistiveSupport-screenReaderStatusChanged.md) and
[AssistiveSupport.isScreenReaderEnabled](Accessibility.AssistiveSupport-isScreenReaderEnabled.md)).
  
  
If you modify the active hierarchy, then you must notify the screen reader by calling
[IAccessibilityNotificationDispatcher.SendLayoutChanged](Accessibility.IAccessibilityNotificationDispatcher.SendLayoutChanged.md) or
[IAccessibilityNotificationDispatcher.SendScreenChanged](Accessibility.IAccessibilityNotificationDispatcher.SendScreenChanged.md) (depending on the scale of the changes).
Modifications in the accessibility hierarchy consist of calls to:

- [AccessibilityHierarchy.AddNode](Accessibility.AccessibilityHierarchy.AddNode.md)
- [AccessibilityHierarchy.Clear](Accessibility.AccessibilityHierarchy.Clear.md)
- [AccessibilityHierarchy.InsertNode](Accessibility.AccessibilityHierarchy.InsertNode.md)
- [AccessibilityHierarchy.MoveNode](Accessibility.AccessibilityHierarchy.MoveNode.md)
- [AccessibilityHierarchy.RemoveNode](Accessibility.AccessibilityHierarchy.RemoveNode.md)
- Modifications to node [AccessibilityNode.frame](Accessibility.AccessibilityNode-frame.md) values.

These APIs are currently supported on the following platforms:

- [RuntimePlatform.Android](RuntimePlatform.Android.md) - starting with Android 8.0 (API level 26)
- [RuntimePlatform.IPhonePlayer](RuntimePlatform.IPhonePlayer.md)
- [RuntimePlatform.OSXPlayer](RuntimePlatform.OSXPlayer.md)
- [RuntimePlatform.WindowsPlayer](RuntimePlatform.WindowsPlayer.md)

**Note**: Only the accessibility hierarchy for the application's main window is supported. Content displayed on
additional windows, such as on secondary displays, is not exposed to screen readers.  
  
 Additional resources:

- [Accessibility for mobile applications](../Manual/accessibility.md)
- [Sample project using the accessibility APIs](https://github.com/Unity-Technologies/a11y-public-sample )

### Properties

| Property | Description |
| --- | --- |
| [rootNodes](Accessibility.AccessibilityHierarchy-rootNodes.md) | The root nodes of the hierarchy. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy-ctor.md) | Initializes and returns an empty AccessibilityHierarchy. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddNode](Accessibility.AccessibilityHierarchy.AddNode.md) | Creates a new AccessibilityNode with the given label and adds it to the hierarchy under the given parent. |
| [Clear](Accessibility.AccessibilityHierarchy.Clear.md) | Resets the hierarchy to an empty state, removing all nodes and the screen reader focus. |
| [ContainsNode](Accessibility.AccessibilityHierarchy.ContainsNode.md) | Verifies whether the given node exists in the accessibility hierarchy. |
| [GetLowestCommonAncestor](Accessibility.AccessibilityHierarchy.GetLowestCommonAncestor.md) | Retrieves the lowest common ancestor of two nodes in the accessibility hierarchy. |
| [InsertNode](Accessibility.AccessibilityHierarchy.InsertNode.md) | Creates a new AccessibilityNode with the given label and inserts it at the given index in the hierarchy, under the given parent. |
| [MoveNode](Accessibility.AccessibilityHierarchy.MoveNode.md) | Moves the node elsewhere in the accessibility hierarchy. For example, under a different parent or at a different position in the parent's child list. |
| [RefreshNodeFrames](Accessibility.AccessibilityHierarchy.RefreshNodeFrames.md) | Refreshes the AccessibilityNode.frame of all nodes in the accessibility hierarchy. |
| [RemoveNode](Accessibility.AccessibilityHierarchy.RemoveNode.md) | Removes the node from the accessibility hierarchy and removes or re-parents its descendants. |
| [TryGetNode](Accessibility.AccessibilityHierarchy.TryGetNode.md) | Tries to retrieve the AccessibilityNode with the given ID in the hierarchy. |
| [TryGetNodeAt](Accessibility.AccessibilityHierarchy.TryGetNodeAt.md) | Tries to retrieve the AccessibilityNode at the given screen coordinates. |
