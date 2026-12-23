---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityRole.Header.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityRole.Header.html"
source_sha256: c689689d93e4f02233e32a6fa630951806920296a93f31c8c669fec06a187221
---

# [AccessibilityRole](Accessibility.AccessibilityRole.md).Header

## Declaration

```csharp

```

### Description

The accessibility node behaves like a heading that divides content into sections, such as the title of a
navigation bar.

On Windows, if this role is set on a node without a [AccessibilityNode.label](Accessibility.AccessibilityNode-label.md), the screen reader
announces the node as a "header". On other platforms, if this role is set on a node, the screen reader
announces the node as a "heading" regardless of whether the node has a label set.
  
  
On mobile platforms, this role enables heading navigation, which allows users to more efficiently navigate
an application by moving from one heading to the next without having to navigate through all the nodes in
between. On Android, this navigation mode can be activated through the "Headings"
[reading control](https://support.google.com/accessibility/android/answer/6006598?hl=en#:~:text=Choose%20reading%20controls )
in TalkBack. On iOS, it can be accessed through the "Headings" control in the
[VoiceOver rotor](https://support.apple.com/en-us/111796 ).
  
  
On macOS, accessibility nodes with this role may be listed in the "Window Spots" menu of the
[VoiceOver rotor](https://support.apple.com/en-us/guide/voiceover/mchlp2719/mac ).
  
  
**Platform support**: On Android, this role is only supported starting with Android 9 (API level 28).
