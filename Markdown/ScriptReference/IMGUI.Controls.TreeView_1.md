---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.html"
source_sha256: 0bf0a5fc0db8150b04aa37e853f0eeee521cc80c2073147305010de88837bff0
---

# TreeView<T0>

class in
UnityEditor.IMGUI.Controls

## Declaration

```csharp

```

### Description

The TreeView is an IMGUI control that lets you create tree views, list views and multi-column tables for Editor tools.

It is customizable with regards to row content rendering, dragging logic, selection logic, searching, sorting and renaming of items. To ensure consistency between TreeViews the following features are not customizable: Foldout arrow rendering, selection rendering, drag markers rendering.  
  
A good place to start is [BuildRoot](IMGUI.Controls.TreeView_1.BuildRoot.md).

### Properties

| Property | Description |
| --- | --- |
| [baseIndent](IMGUI.Controls.TreeView_1-baseIndent.md) | Indent used for all rows before the tree foldout arrows and content. |
| [cellMargin](IMGUI.Controls.TreeView_1-cellMargin.md) | When using a MultiColumnHeader this value adjusts the cell rects provided for all columns except the tree foldout column. |
| [columnIndexForTreeFoldouts](IMGUI.Controls.TreeView_1-columnIndexForTreeFoldouts.md) | When using a MultiColumnHeader this value should be set to the column index in which the foldout arrows should appear. |
| [customFoldoutYOffset](IMGUI.Controls.TreeView_1-customFoldoutYOffset.md) | Custom vertical offset of the foldout arrow. |
| [depthIndentWidth](IMGUI.Controls.TreeView_1-depthIndentWidth.md) | Value that returns how far the foldouts are indented for each increasing depth value. |
| [enableItemHovering](IMGUI.Controls.TreeView_1-enableItemHovering.md) | Set this property true if item hover effect is wanted. Default value is false. |
| [extraSpaceBeforeIconAndLabel](IMGUI.Controls.TreeView_1-extraSpaceBeforeIconAndLabel.md) | Value to control the spacing before the default icon and label. Can be used e.g for placing a toggle button to the left of the content. |
| [foldoutOverride](IMGUI.Controls.TreeView_1-foldoutOverride.md) | Register a callback to this property to override the Foldout button in the TreeView. |
| [foldoutWidth](IMGUI.Controls.TreeView_1-foldoutWidth.md) | Width of the built-in foldout arrow. |
| [getNewSelectionOverride](IMGUI.Controls.TreeView_1-getNewSelectionOverride.md) | Register a callback to this field to override how the TreeView handles selection changes in response to keys and mouse clicks. |
| [hasSearch](IMGUI.Controls.TreeView_1-hasSearch.md) | The current search state of the TreeView. |
| [hoveredItem](IMGUI.Controls.TreeView_1-hoveredItem.md) | Use this property to detect which TreeViewItem the mouse cursor is currently hovering over in the TreeView. This property is only valid if the enableItemHovering property has been set to true. |
| [isDragging](IMGUI.Controls.TreeView_1-isDragging.md) | True if the user is currently dragging one or more items in the TreeView, and false otherwise. |
| [isInitialized](IMGUI.Controls.TreeView_1-isInitialized.md) | The TreeView is initialized by calling Reload(). Therefore returns false until Reload() is called the first time. |
| [multiColumnHeader](IMGUI.Controls.TreeView_1-multiColumnHeader.md) | Get the MultiColumnHeader of the TreeView. Can be null if the TreeView was created without a MultiColumnHeader. |
| [rootItem](IMGUI.Controls.TreeView_1-rootItem.md) | The hidden root item of the TreeView (it is never rendered). |
| [rowHeight](IMGUI.Controls.TreeView_1-rowHeight.md) | The fixed height used for each row in the TreeView if GetCustomRowHeight have not been overridden. |
| [searchString](IMGUI.Controls.TreeView_1-searchString.md) | Current search string of the TreeView. |
| [showAlternatingRowBackgrounds](IMGUI.Controls.TreeView_1-showAlternatingRowBackgrounds.md) | Enable this to show alternating row background colors. |
| [showBorder](IMGUI.Controls.TreeView_1-showBorder.md) | Enable this to show a border around the TreeView. |
| [showingHorizontalScrollBar](IMGUI.Controls.TreeView_1-showingHorizontalScrollBar.md) | Returns true if the horizontal scroll bar is showing, otherwise false. |
| [showingVerticalScrollBar](IMGUI.Controls.TreeView_1-showingVerticalScrollBar.md) | Returns true if the vertical scroll bar is showing, otherwise false. |
| [state](IMGUI.Controls.TreeView_1-state.md) | The state of the TreeView (expanded state, selection, scroll etc.) |
| [totalHeight](IMGUI.Controls.TreeView_1-totalHeight.md) | Returns the sum of the TreeView row heights, the MultiColumnHeader height (if used) and the border (if used). |
| [treeViewControlID](IMGUI.Controls.TreeView_1-treeViewControlID.md) | The controlID used by the TreeView to obtain keyboard control focus. |
| [treeViewRect](IMGUI.Controls.TreeView_1-treeViewRect.md) | The Rect the TreeView is being rendered to. |
| [useScrollView](IMGUI.Controls.TreeView_1-useScrollView.md) | When drawing the TreeView contents, will it be enclosed within a ScrollView? |

### Constructors

| Constructor | Description |
| --- | --- |
| [TreeView\_1](IMGUI.Controls.TreeView_1-ctor.md) | The TreeView is always constructed with a state object and optionally a multi-column header object if a header is needed. |

### Public Methods

| Method | Description |
| --- | --- |
| [BeginRename](IMGUI.Controls.TreeView_1.BeginRename.md) | Shows the rename overlay for a TreeViewItem. |
| [CollapseAll](IMGUI.Controls.TreeView_1.CollapseAll.md) | Collapse all expanded items in the TreeView. |
| [EndRename](IMGUI.Controls.TreeView_1.EndRename.md) | Ends renaming if the rename overlay is shown. If called while the rename overlay is not being shown, this method does nothing. |
| [ExpandAll](IMGUI.Controls.TreeView_1.ExpandAll.md) | Expand all collapsed items in the TreeView. |
| [FrameItem](IMGUI.Controls.TreeView_1.FrameItem.md) | This will reveal the item with ID id (by expanding the ancestors of that item) and will make sure it is visible in the ScrollView. |
| [GetExpanded](IMGUI.Controls.TreeView_1.GetExpanded.md) | Returns a list of TreeViewItem IDs that are currently expanded in the TreeView. |
| [GetRows](IMGUI.Controls.TreeView_1.GetRows.md) | This is the list of TreeViewItems that have been built in BuildRows. |
| [GetSelection](IMGUI.Controls.TreeView_1.GetSelection.md) | Returns the list of TreeViewItem IDs that are currently selected. |
| [HasFocus](IMGUI.Controls.TreeView_1.HasFocus.md) | Returns true if the TreeView and its EditorWindow have keyboard focus. |
| [HasSelection](IMGUI.Controls.TreeView_1.HasSelection.md) | Returns true if the TreeView has a selection. |
| [IsExpanded](IMGUI.Controls.TreeView_1.IsExpanded.md) | Returns true if the TreeViewItem with ID id is currently expanded. |
| [IsSelected](IMGUI.Controls.TreeView_1.IsSelected.md) | Returns true if the TreeViewItem with ID id is currently selected. |
| [OnGUI](IMGUI.Controls.TreeView_1.OnGUI.md) | This is the main GUI method of the TreeView, where the TreeViewItems are processed and drawn. |
| [Reload](IMGUI.Controls.TreeView_1.Reload.md) | Call this to force the TreeView to reload its data. This in turn causes BuildRoot and BuildRows to be called. |
| [Repaint](IMGUI.Controls.TreeView_1.Repaint.md) | Request a repaint of the window that the TreeView is rendered in. |
| [SelectAllRows](IMGUI.Controls.TreeView_1.SelectAllRows.md) | Selects all rows in the TreeView. |
| [SetExpanded](IMGUI.Controls.TreeView_1.SetExpanded.md) | Set a single TreeViewItem to be expanded or collapsed. |
| [SetExpandedRecursive](IMGUI.Controls.TreeView_1.SetExpandedRecursive.md) | Expand or collapse all items under item with id. |
| [SetFocus](IMGUI.Controls.TreeView_1.SetFocus.md) | Calling this function changes the keyboard focus to the TreeView. |
| [SetFocusAndEnsureSelectedItem](IMGUI.Controls.TreeView_1.SetFocusAndEnsureSelectedItem.md) | Calling this function changes the keyboard focus to the TreeView and ensures an item is selected. Use this function to enable key navigation of the TreeView. |
| [SetSelection](IMGUI.Controls.TreeView_1.SetSelection.md) | Set the selected items of the TreeView. |

### Protected Methods

| Method | Description |
| --- | --- |
| [AddExpandedRows](IMGUI.Controls.TreeView_1.AddExpandedRows.md) | Adds the expanded rows of the full tree to the input list. Only use this method if a full tree was built in BuildRoot. |
| [AfterRowsGUI](IMGUI.Controls.TreeView_1.AfterRowsGUI.md) | This is called after all rows have their RowGUI called. |
| [BeforeRowsGUI](IMGUI.Controls.TreeView_1.BeforeRowsGUI.md) | This is called before any rows have their RowGUI called. |
| [BuildRoot](IMGUI.Controls.TreeView_1.BuildRoot.md) | Abstract method that is required to be implemented. By default this method should create the full tree of TreeViewItems and return the root. |
| [BuildRows](IMGUI.Controls.TreeView_1.BuildRows.md) | Override this method to take control of how the rows are generated. |
| [CanBeParent](IMGUI.Controls.TreeView_1.CanBeParent.md) | Override this method to control which items are allowed to be parents. |
| [CanChangeExpandedState](IMGUI.Controls.TreeView_1.CanChangeExpandedState.md) | Override this method to control whether an item can be expanded or collapsed by key or mouse. |
| [CanMultiSelect](IMGUI.Controls.TreeView_1.CanMultiSelect.md) | Override this method to control whether the item can be part of a multiselection. |
| [CanRename](IMGUI.Controls.TreeView_1.CanRename.md) | Override this method to control whether the item can be renamed using a keyboard shortcut or when clicking an already selected item. |
| [CanStartDrag](IMGUI.Controls.TreeView_1.CanStartDrag.md) | This function is called whenever a TreeViewItem is clicked and dragged. It returns false by default. |
| [CenterRectUsingSingleLineHeight](IMGUI.Controls.TreeView_1.CenterRectUsingSingleLineHeight.md) | Modifies the input rect so it is centered and have a height equal to EditorGUIUtility.singleLineHeight. |
| [CommandEventHandling](IMGUI.Controls.TreeView_1.CommandEventHandling.md) | This function is called automatically and handles the ExecuteCommand events for “SelectAll” and “FrameSelection”. Override this function to extend or avoid Command events. |
| [ContextClicked](IMGUI.Controls.TreeView_1.ContextClicked.md) | Override this method to handle context clicks outside any items (but still in the TreeView rect). |
| [ContextClickedItem](IMGUI.Controls.TreeView_1.ContextClickedItem.md) | Override this method to handle a context click on an item with ID TreeViewItem<T0>.id. |
| [DoesItemMatchSearch](IMGUI.Controls.TreeView_1.DoesItemMatchSearch.md) | Override this function to extend or change the search behavior. |
| [DoubleClickedItem](IMGUI.Controls.TreeView_1.DoubleClickedItem.md) | Override this method to handle double click events on an item. |
| [ExpandedStateChanged](IMGUI.Controls.TreeView_1.ExpandedStateChanged.md) | Override to get notified when items are expanded or collapsed. This is a general notification that the expanded state has changed. |
| [FindItem](IMGUI.Controls.TreeView_1.FindItem.md) | Finds a TreeViewItem by an ID. |
| [FindRowOfItem](IMGUI.Controls.TreeView_1.FindRowOfItem.md) | Returns the row of the given TreeViewItem. |
| [FindRows](IMGUI.Controls.TreeView_1.FindRows.md) | Useful for converting from TreeViewItem IDs to TreeViewItems using the current rows. |
| [GetAncestors](IMGUI.Controls.TreeView_1.GetAncestors.md) | This method is e.g. used for revealing items that are currently under a collapsed item. |
| [GetCellRectForTreeFoldouts](IMGUI.Controls.TreeView_1.GetCellRectForTreeFoldouts.md) | Utility for multi column setups. This method will clip the input rowRect against the column rect defined by columnIndexForTreeFoldouts to get the cell rect where the the foldout arrows appear. |
| [GetContentIndent](IMGUI.Controls.TreeView_1.GetContentIndent.md) | Returns the horizontal content offset for an item. This is where the content should begin (after the foldout arrow). |
| [GetCustomRowHeight](IMGUI.Controls.TreeView_1.GetCustomRowHeight.md) | Override to control individual row heights. |
| [GetDescendantsThatHaveChildren](IMGUI.Controls.TreeView_1.GetDescendantsThatHaveChildren.md) | Returns all descendants for the item with ID id that have children. |
| [GetFirstAndLastVisibleRows](IMGUI.Controls.TreeView_1.GetFirstAndLastVisibleRows.md) | Returns the first and the last indices of the rows that are visible in the scroll view of the TreeView. |
| [GetFoldoutIndent](IMGUI.Controls.TreeView_1.GetFoldoutIndent.md) | Returns the horizontal foldout offset for an item. This is where the foldout arrow is rendered. |
| [GetRenameRect](IMGUI.Controls.TreeView_1.GetRenameRect.md) | Override this method if custom GUI handling are used in RowGUI. This method for controls where the rename overlay appears. |
| [GetRowRect](IMGUI.Controls.TreeView_1.GetRowRect.md) | Get the rect for a row. |
| [HandleDragAndDrop](IMGUI.Controls.TreeView_1.HandleDragAndDrop.md) | Override this function to control the drag and drop behavior of the TreeView. |
| [KeyEvent](IMGUI.Controls.TreeView_1.KeyEvent.md) | Override this method to handle events when the TreeView has keyboard focus. |
| [RefreshCustomRowHeights](IMGUI.Controls.TreeView_1.RefreshCustomRowHeights.md) | Refreshes the cache of custom row rects based on the heights returned by GetCustomRowHeight. |
| [RenameEnded](IMGUI.Controls.TreeView_1.RenameEnded.md) | Called when rename ends either by the user completing the renaming process, when the rename overlay loses focus or is closed using EndRename. |
| [RowGUI](IMGUI.Controls.TreeView_1.RowGUI.md) | Override this method to add custom GUI content for the rows in the TreeView. |
| [SearchChanged](IMGUI.Controls.TreeView_1.SearchChanged.md) | Override the method to get notified of search string changes. |
| [SelectionChanged](IMGUI.Controls.TreeView_1.SelectionChanged.md) | Override the method to get notified of selection changes. |
| [SelectionClick](IMGUI.Controls.TreeView_1.SelectionClick.md) | Use this method in RowGUI to peform the logic of a mouse click. |
| [SetupDragAndDrop](IMGUI.Controls.TreeView_1.SetupDragAndDrop.md) | This function is called when CanStartDrag returns true. |
| [SingleClickedItem](IMGUI.Controls.TreeView_1.SingleClickedItem.md) | Override this method to handle single click events on an item. |
| [SortItemIDsInRowOrder](IMGUI.Controls.TreeView_1.SortItemIDsInRowOrder.md) | Returns a list sorted in the order in which they are shown in the TreeView. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateChildListForCollapsedParent](IMGUI.Controls.TreeView_1.CreateChildListForCollapsedParent.md) | Creates a dummy TreeViewItem list. Useful when overriding BuildRows to prevent building a full tree of items. |
| [IsChildListForACollapsedParent](IMGUI.Controls.TreeView_1.IsChildListForACollapsedParent.md) | Utility method for checking if the childList is identical to the one returned by the CreateChildListForCollapsedParent method. |
| [SetupDepthsFromParentsAndChildren](IMGUI.Controls.TreeView_1.SetupDepthsFromParentsAndChildren.md) | Utility method using the depth of the input TreeViewItem to set the correct depths for all its descendant TreeViewItems. |
| [SetupParentsAndChildrenFromDepths](IMGUI.Controls.TreeView_1.SetupParentsAndChildrenFromDepths.md) | Utility method for initializing all the parent and children properties of the rows using the order and the depths values that have been set. |

### Delegates

| Delegate | Description |
| --- | --- |
| [DoFoldoutCallback](IMGUI.Controls.TreeView_1.DoFoldoutCallback.md) | Callback signature used to override the TreeView foldout. See foldoutOverride. |
| [GetNewSelectionFunction](IMGUI.Controls.TreeView_1.GetNewSelectionFunction.md) | A callback which determines how TreeView handles selection changes in response to keys and mouse clicks. |
