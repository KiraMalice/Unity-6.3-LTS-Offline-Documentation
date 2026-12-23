---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ITextSelection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ITextSelection.html"
source_sha256: eeb4c9104162d0873989f7ffa6c32cb008a166fb73d64ec053adfb7b843d5b98
---

# ITextSelection

interface in
UnityEngine.UIElements

## Declaration

```csharp

```

### Description

Interface to access a TextElement selection and cursor information
This interface is not meant to be implemented explicitly
as its declaration might change in the future.

### Properties

| Property | Description |
| --- | --- |
| [cursorIndex](UIElements.ITextSelection-cursorIndex.md) | This is the cursor index in the text presented. |
| [cursorPosition](UIElements.ITextSelection-cursorPosition.md) | The position of the text cursor inside the element's VisualElement.contentRect. |
| [doubleClickSelectsWord](UIElements.ITextSelection-doubleClickSelectsWord.md) | Controls whether double-clicking selects the word under the mouse pointer. |
| [isSelectable](UIElements.ITextSelection-isSelectable.md) | Returns true if the field is selectable. |
| [selectAllOnFocus](UIElements.ITextSelection-selectAllOnFocus.md) | Controls whether the element's content is selected upon receiving focus. |
| [selectAllOnMouseUp](UIElements.ITextSelection-selectAllOnMouseUp.md) | Controls whether the element's content is selected when you mouse up for the first time. |
| [selectIndex](UIElements.ITextSelection-selectIndex.md) | This is the selection index in the text presented. |
| [tripleClickSelectsLine](UIElements.ITextSelection-tripleClickSelectsLine.md) | Controls whether triple-clicking selects the entire line under the mouse pointer. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetCursorPositionFromStringIndex](UIElements.ITextSelection.GetCursorPositionFromStringIndex.md) | The position inside the element's content box where the text cursor would be if it were at the selected index. |
| [HasSelection](UIElements.ITextSelection.HasSelection.md) | Return true is the TextElement has a selection. |
| [MoveBackward](UIElements.ITextSelection.MoveBackward.md) | Moves the cursor backward by one character. |
| [MoveForward](UIElements.ITextSelection.MoveForward.md) | Moves the cursor forward by one character. |
| [MoveToEndOfPreviousWord](UIElements.ITextSelection.MoveToEndOfPreviousWord.md) | Moves the cursor to the end of the previous word. |
| [MoveToParagraphEnd](UIElements.ITextSelection.MoveToParagraphEnd.md) | Moves the cursor to the end of the current paragraph. |
| [MoveToParagraphStart](UIElements.ITextSelection.MoveToParagraphStart.md) | Moves the cursor to the start of the current paragraph. |
| [MoveToStartOfNextWord](UIElements.ITextSelection.MoveToStartOfNextWord.md) | Moves the cursor to the start of the next word. |
| [MoveWordBackward](UIElements.ITextSelection.MoveWordBackward.md) | Moves one word backward. |
| [MoveWordForward](UIElements.ITextSelection.MoveWordForward.md) | Moves one word forward. |
| [SelectAll](UIElements.ITextSelection.SelectAll.md) | Selects all the text contained in the field. |
| [SelectNone](UIElements.ITextSelection.SelectNone.md) | Remove selection |
| [SelectRange](UIElements.ITextSelection.SelectRange.md) | Select text between cursorIndex and selectIndex. |

### Events

| Event | Description |
| --- | --- |
| [OnCursorIndexChange](UIElements.ITextSelection.OnCursorIndexChange.md) | Event that is triggered when the cursor index changes. |
| [OnSelectIndexChange](UIElements.ITextSelection.OnSelectIndexChange.md) | Event that is triggered when the selection index changes. |
