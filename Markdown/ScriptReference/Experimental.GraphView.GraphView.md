---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphView.html"
source_sha256: a794cfb0a88e66dc02a78433ff07d1c900c8f4596678474241e4b20bfcf78066
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# GraphView

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[UIElements.VisualElement](UIElements.VisualElement.md)

  

Implements interfaces:[ISelection](Experimental.GraphView.ISelection.md)

## Declaration

```csharp

```

### Description

Main GraphView class.

### Properties

| Property | Description |
| --- | --- |
| [canPasteSerializedData](Experimental.GraphView.GraphView-canPasteSerializedData.md) | Ask whether or not the serialized data can be pasted. |
| [contentViewContainer](Experimental.GraphView.GraphView-contentViewContainer.md) | Main content container. |
| [deleteSelection](Experimental.GraphView.GraphView-deleteSelection.md) | Delete selection callback. |
| [edges](Experimental.GraphView.GraphView-edges.md) | All edges in the graph. |
| [elementResized](Experimental.GraphView.GraphView-elementResized.md) | Element resized callback. |
| [elementsAddedToGroup](Experimental.GraphView.GraphView-elementsAddedToGroup.md) | Callback for when GraphElements are added to the group. |
| [elementsInsertedToStackNode](Experimental.GraphView.GraphView-elementsInsertedToStackNode.md) | Callback for when GraphElements are inserted into a StackNode. |
| [elementsRemovedFromGroup](Experimental.GraphView.GraphView-elementsRemovedFromGroup.md) | Callback for when GraphElements are removed from the group. |
| [elementsRemovedFromStackNode](Experimental.GraphView.GraphView-elementsRemovedFromStackNode.md) | Callback for when GraphElements are removed from a StackNode. |
| [graphElements](Experimental.GraphView.GraphView-graphElements.md) | All GraphElements in the graph. |
| [graphViewChanged](Experimental.GraphView.GraphView-graphViewChanged.md) | Callback for when certain changes have occured in the graph. See GraphViewChange. |
| [groupTitleChanged](Experimental.GraphView.GraphView-groupTitleChanged.md) | Callback for when a group title is changed. |
| [isReframable](Experimental.GraphView.GraphView-isReframable.md) | Whether or not the selection is reframable. |
| [maxScale](Experimental.GraphView.GraphView-maxScale.md) | Max zoom level. |
| [minScale](Experimental.GraphView.GraphView-minScale.md) | Min zoom level. |
| [nodeCreationRequest](Experimental.GraphView.GraphView-nodeCreationRequest.md) | Callback for when the user requests to display the node creation window. |
| [nodes](Experimental.GraphView.GraphView-nodes.md) | All nodes currently in the graph. |
| [placematContainer](Experimental.GraphView.GraphView-placematContainer.md) | The PlacematContainer used by the GraphView. |
| [ports](Experimental.GraphView.GraphView-ports.md) | All ports currently in the graph. |
| [referenceScale](Experimental.GraphView.GraphView-referenceScale.md) | Reference zoom level. |
| [scale](Experimental.GraphView.GraphView-scale.md) | Current graph zoom level. |
| [scaleStep](Experimental.GraphView.GraphView-scaleStep.md) | Zoom step. See ContentZoomer.scaleStep for details. |
| [selection](Experimental.GraphView.GraphView-selection.md) | All currently selected elements in the graph. |
| [serializeGraphElements](Experimental.GraphView.GraphView-serializeGraphElements.md) | Callback for serializing graph elements for copy/paste and other actions. |
| [supportsWindowedBlackboard](Experimental.GraphView.GraphView-supportsWindowedBlackboard.md) | Set to true when this GraphView supports windowed Blackboards. Set to false otherwise. |
| [unserializeAndPaste](Experimental.GraphView.GraphView-unserializeAndPaste.md) | Callback for unserializing graph elements and adding them to the graph. |
| [viewport](Experimental.GraphView.GraphView-viewport.md) | The graph's viewport. This is currently just itself. |
| [viewTransform](Experimental.GraphView.GraphView-viewTransform.md) | Graph's view transform. |
| [viewTransformChanged](Experimental.GraphView.GraphView-viewTransformChanged.md) | View transform changed callback. |
| [zoomerMaxElementCountWithPixelCacheRegen](Experimental.GraphView.GraphView-zoomerMaxElementCountWithPixelCacheRegen.md) | Number of elements in the graph above which the zoom manipulator will turn off pixel cache regeneration on each tick to avoid performance drops. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddElement](Experimental.GraphView.GraphView.AddElement.md) | Add new GraphElement. Should use this instead of Add() for adding GraphElements. |
| [AddLayer](Experimental.GraphView.GraphView.AddLayer.md) | Adds a new layer to the GraphView. |
| [AddToSelection](Experimental.GraphView.GraphView.AddToSelection.md) | Add element to selection. |
| [BuildContextualMenu](Experimental.GraphView.GraphView.BuildContextualMenu.md) | Add menu items to the contextual menu. |
| [CalculateRectToFitAll](Experimental.GraphView.GraphView.CalculateRectToFitAll.md) | Calculate the rectangle size and position to fit all elements in graph. |
| [ClearSelection](Experimental.GraphView.GraphView.ClearSelection.md) | Clear selection. |
| [DeleteElements](Experimental.GraphView.GraphView.DeleteElements.md) | Remove elements from the graph view. |
| [DeleteSelection](Experimental.GraphView.GraphView.DeleteSelection.md) | Delete selected elements. |
| [FrameAll](Experimental.GraphView.GraphView.FrameAll.md) | Focus view all elements in the graph. |
| [FrameNext](Experimental.GraphView.GraphView.FrameNext.md) | Focus view on the next element after the one currently selected. |
| [FrameOrigin](Experimental.GraphView.GraphView.FrameOrigin.md) | Focus view on the graph's origin. |
| [FramePrev](Experimental.GraphView.GraphView.FramePrev.md) | Focus view on the previous element before the one currently selected. |
| [FrameSelection](Experimental.GraphView.GraphView.FrameSelection.md) | Focus view on currently selected elements. |
| [GetBlackboard](Experimental.GraphView.GraphView.GetBlackboard.md) | Gets the blackboard associated with this GraphView. |
| [GetCompatiblePorts](Experimental.GraphView.GraphView.GetCompatiblePorts.md) | Get all ports compatible with given port. |
| [GetEdgeByGuid](Experimental.GraphView.GraphView.GetEdgeByGuid.md) | Get edge by its GUID. |
| [GetElementByGuid](Experimental.GraphView.GraphView.GetElementByGuid.md) | Get any element with a given GUID. |
| [GetNodeByGuid](Experimental.GraphView.GraphView.GetNodeByGuid.md) | Get node with a given GUID. |
| [GetPortByGuid](Experimental.GraphView.GraphView.GetPortByGuid.md) | Get port by its GUID. |
| [GetPortCenterOverride](Experimental.GraphView.GraphView.GetPortCenterOverride.md) | Gets another location for a specific port and checks if the port has an overridden position. |
| [ReleaseBlackboard](Experimental.GraphView.GraphView.ReleaseBlackboard.md) | Releases an associated blackboard from this GraphView. |
| [RemoveElement](Experimental.GraphView.GraphView.RemoveElement.md) | Remove element from the graph. |
| [RemoveFromSelection](Experimental.GraphView.GraphView.RemoveFromSelection.md) | Remove element from selection. |
| [SetupZoom](Experimental.GraphView.GraphView.SetupZoom.md) | Setup zoom properties. |
| [UpdateViewTransform](Experimental.GraphView.GraphView.UpdateViewTransform.md) | Update the viewport transform. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CanPasteSerializedData](Experimental.GraphView.GraphView.CanPasteSerializedData.md) | Default method for checking if serialized data can be pasted. |
| [CreatePlacematContainer](Experimental.GraphView.GraphView.CreatePlacematContainer.md) | Override this method, in a derived class, to create a custom PlacematContainer. |
| [DeleteSelectionOperation](Experimental.GraphView.GraphView.DeleteSelectionOperation.md) | Default method for deleting selection. |
| [SerializeGraphElements](Experimental.GraphView.GraphView.SerializeGraphElements.md) | Default method for serializing graph elements. |
| [UnserializeAndPasteOperation](Experimental.GraphView.GraphView.UnserializeAndPasteOperation.md) | Default method for unserializing elements and pasting. |
| [ValidateTransform](Experimental.GraphView.GraphView.ValidateTransform.md) | Validate the view transform. |

### Static Methods

| Method | Description |
| --- | --- |
| [CalculateFrameTransform](Experimental.GraphView.GraphView.CalculateFrameTransform.md) | Calculate the view transform based on zoom level and the size of the window or parent. |
| [CollectElements](Experimental.GraphView.GraphView.CollectElements.md) | Retrieves the set of elements that match a specified condition. The matching elements are selected from an enumerable of graph elements. |

### Delegates

| Delegate | Description |
| --- | --- |
| [CanPasteSerializedDataDelegate](Experimental.GraphView.GraphView.CanPasteSerializedDataDelegate.md) | Delegate for checking if serialized data can be pasted. |
| [DeleteSelectionDelegate](Experimental.GraphView.GraphView.DeleteSelectionDelegate.md) | Delegate for deleting selection. |
| [ElementResized](Experimental.GraphView.GraphView.ElementResized.md) | Element resized delegate. |
| [GraphViewChanged](Experimental.GraphView.GraphView.GraphViewChanged.md) | Delegate used to indicate a change in GraphView usualy done by a Manipulator. |
| [SerializeGraphElementsDelegate](Experimental.GraphView.GraphView.SerializeGraphElementsDelegate.md) | Delegate for serializing graph elements. |
| [UnserializeAndPasteDelegate](Experimental.GraphView.GraphView.UnserializeAndPasteDelegate.md) | Delegate for unserializing and pasting elements. |
| [ViewTransformChanged](Experimental.GraphView.GraphView.ViewTransformChanged.md) | View transform changed (zoom) delegate. |

### Inherited Members

### Static Properties

| Property | Description |
| --- | --- |
| [disabledUssClassName](UIElements.VisualElement-disabledUssClassName.md) | USS class name of local disabled elements. |

### Properties

| Property | Description |
| --- | --- |
| [canGrabFocus](UIElements.Focusable-canGrabFocus.md) | Whether the element can be focused. |
| [delegatesFocus](UIElements.Focusable-delegatesFocus.md) | Whether the element delegates the focus to its children. |
| [focusable](UIElements.Focusable-focusable.md) | Whether an element can potentially receive focus. |
| [focusController](UIElements.Focusable-focusController.md) | Returns the focus controller for this element. |
| [tabIndex](UIElements.Focusable-tabIndex.md) | An integer used to sort focusable elements in the focus ring. Must be greater than or equal to zero. |
| [childCount](UIElements.VisualElement-childCount.md) | Number of child elements in this object's contentContainer. |
| [contentContainer](UIElements.VisualElement-contentContainer.md) | Logical container where child elements are added. If a child is added to this element, the child is added to this element's content container instead. |
| [contentRect](UIElements.VisualElement-contentRect.md) | The rectangle of the content area of the element, in the local space of the element. (Read Only) |
| [customStyle](UIElements.VisualElement-customStyle.md) | The custom style properties accessor of a VisualElement (Read Only). |
| [dataSource](UIElements.VisualElement-dataSource.md) | Assigns a data source to this VisualElement which overrides any inherited data source. This data source is inherited by all children. |
| [dataSourcePath](UIElements.VisualElement-dataSourcePath.md) | Path from the data source to the value. |
| [dataSourceType](UIElements.VisualElement-dataSourceType.md) | The possible type of data source assignable to this VisualElement. This information is only used by the UI Builder as a hint to provide some completion to the data source path field when the effective data source cannot be specified at design time. |
| [disablePlayModeTint](UIElements.VisualElement-disablePlayModeTint.md) | Play-mode tint is applied by default unless this is set to true. It's applied hierarchically to this VisualElement and to all its children that exist on an editor panel. |
| [enabledInHierarchy](UIElements.VisualElement-enabledInHierarchy.md) | Returns true if the VisualElement is enabled in its own hierarchy. |
| [enabledSelf](UIElements.VisualElement-enabledSelf.md) | Returns true if the VisualElement is enabled locally. |
| [experimental](UIElements.VisualElement-experimental.md) | Returns the UIElements experimental interfaces. |
| [generateVisualContent](UIElements.VisualElement-generateVisualContent.md) | Delegate function to generate the visual content of a visual element. |
| [hasActivePseudoState](UIElements.VisualElement-hasActivePseudoState.md) | Returns true if this element matches the :active pseudo-class. |
| [hasCheckedPseudoState](UIElements.VisualElement-hasCheckedPseudoState.md) | Returns true if this element matches the :checked pseudo-class. |
| [hasDisabledPseudoState](UIElements.VisualElement-hasDisabledPseudoState.md) | Returns true if this element matches the :disabled pseudo-class. |
| [hasEnabledPseudoState](UIElements.VisualElement-hasEnabledPseudoState.md) | Returns true if this element matches the :enabled pseudo-class. |
| [hasFocusPseudoState](UIElements.VisualElement-hasFocusPseudoState.md) | Returns true if this element matches the :focus pseudo-class. |
| [hasHoverPseudoState](UIElements.VisualElement-hasHoverPseudoState.md) | Returns true if this element matches the :hover pseudo-class. |
| [hasInactivePseudoState](UIElements.VisualElement-hasInactivePseudoState.md) | Returns true if this element matches the :inactive pseudo-class. |
| [hasRootPseudoState](UIElements.VisualElement-hasRootPseudoState.md) | Returns true if this element matches the :root pseudo-class. |
| [hierarchy](UIElements.VisualElement-hierarchy.md) | Access to this element physical hierarchy |
| [languageDirection](UIElements.VisualElement-languageDirection.md) | Indicates the directionality of the element's text. The value will propagate to the element's children. |
| [layout](UIElements.VisualElement-layout.md) | The position and size of the VisualElement relative to its parent, as computed by the layout system. (Read Only) |
| [localBound](UIElements.VisualElement-localBound.md) | Returns a Rect representing the Axis-aligned Bounding Box (AABB) after applying the transform, but before applying the layout translation. |
| [name](UIElements.VisualElement-name.md) | The name of this VisualElement. |
| [paddingRect](UIElements.VisualElement-paddingRect.md) | The rectangle of the padding area of the element, in the local space of the element. |
| [panel](UIElements.VisualElement-panel.md) | The panel onto which this VisualElement is attached. |
| [parent](UIElements.VisualElement-parent.md) | The parent of this VisualElement. |
| [pickingMode](UIElements.VisualElement-pickingMode.md) | Determines if this element can be the target of pointer events or picked by IPanel.Pick queries. |
| [resolvedStyle](UIElements.VisualElement-resolvedStyle.md) | The final rendered style values of a visual element, as it's rendered in the current frame.(Read Only) |
| [scaledPixelsPerPoint](UIElements.VisualElement-scaledPixelsPerPoint.md) | Return the resulting scaling from the panel that considers the screen DPI and the customizable scaling factor, but not the transform scale of the element and its ancestors. See Panel.scaledPixelsPerPoint. This should only be called on elements that are part of a panel. |
| [schedule](UIElements.VisualElement-schedule.md) | Retrieves the IVisualElementScheduler associated to this VisualElement. Use it to enqueue actions. |
| [style](UIElements.VisualElement-style.md) | Sets the style values on a VisualElement. |
| [styleSheets](UIElements.VisualElement-styleSheets.md) | Returns a VisualElementStyleSheetSet that manipulates style sheets attached to this element. |
| [this[int]](UIElements.VisualElement.Index_operator.md) | Retrieves the child element at a specific index. |
| [tooltip](UIElements.VisualElement-tooltip.md) | Text to display inside an information box after the user hovers the element for a small amount of time. This is only supported in the Editor UI. |
| [usageHints](UIElements.VisualElement-usageHints.md) | A combination of hint values that specify high-level intended usage patterns for the VisualElement. This property can only be set when the VisualElement is not yet part of a Panel. Once part of a Panel, this property becomes effectively read-only, and attempts to change it will throw an exception. The specification of proper UsageHints drives the system to make better decisions on how to process or accelerate certain operations based on the anticipated usage pattern. Note that those hints do not affect behavioral or visual results, but only affect the overall performance of the panel and the elements within. It's advised to always consider specifying the proper UsageHints, but keep in mind that some UsageHints might be internally ignored under certain conditions (e.g. due to hardware limitations on the target platform). |
| [userData](UIElements.VisualElement-userData.md) | This property can be used to associate application-specific user data with this VisualElement. |
| [viewDataKey](UIElements.VisualElement-viewDataKey.md) | Used for view data persistence, such as tree expanded states, scroll position, or zoom level. |
| [visible](UIElements.VisualElement-visible.md) | Indicates whether or not this element should be rendered. |
| [visualTreeAssetSource](UIElements.VisualElement-visualTreeAssetSource.md) | Stores the asset reference, if the generated element is cloned from a VisualTreeAsset. |
| [worldBound](UIElements.VisualElement-worldBound.md) | Returns the axis-aligned bounding box of the element in panel coordinates after the cumulative transform from the IPanel root. |
| [worldTransform](UIElements.VisualElement-worldTransform.md) | Returns a matrix that cumulates the following transformations (in order): Local scalingLocal rotationLocal translationLayout translationParent worldTransform (recursive definition - consider the identity matrix when there's no parent) |

### Public Methods

| Method | Description |
| --- | --- |
| [HasBubbleUpHandlers](UIElements.CallbackEventHandler.HasBubbleUpHandlers.md) | Return true if event handlers for the event propagation BubbleUp phase have been attached to this object. |
| [HasTrickleDownHandlers](UIElements.CallbackEventHandler.HasTrickleDownHandlers.md) | Returns true if event handlers, for the event propagation TrickleDown phase, are attached to this object. |
| [RegisterCallback](UIElements.CallbackEventHandler.RegisterCallback.md) | Adds an event handler to the instance. |
| [RegisterCallbackOnce](UIElements.CallbackEventHandler.RegisterCallbackOnce.md) | Adds an event handler to the instance. The event handler is automatically unregistered after it has been invoked exactly once. |
| [UnregisterAllRemovableCallbacks](UIElements.CallbackEventHandler.UnregisterAllRemovableCallbacks.md) | Removes all callbacks registered with CallbackOptions.Removable from the instance. |
| [UnregisterCallback](UIElements.CallbackEventHandler.UnregisterCallback.md) | Remove callback from the instance. |
| [Blur](UIElements.Focusable.Blur.md) | Tell the element to release the focus. |
| [Focus](UIElements.Focusable.Focus.md) | Attempts to give the focus to this element. |
| [Add](UIElements.VisualElement.Add.md) | Adds an element to the contentContainer of this element. |
| [AddToClassList](UIElements.VisualElement.AddToClassList.md) | Adds a class to the class list of the element in order to assign styles from USS. Note the class name is case-sensitive. |
| [BringToFront](UIElements.VisualElement.BringToFront.md) | Brings this element to the end of its parent children list. The element will be visually in front of any overlapping sibling elements. |
| [Children](UIElements.VisualElement.Children.md) | Returns the elements from its contentContainer. |
| [ClassListContains](UIElements.VisualElement.ClassListContains.md) | Searches for a class in the class list of this element. |
| [Clear](UIElements.VisualElement.Clear.md) | Remove all child elements from this element's contentContainer |
| [ClearBinding](UIElements.VisualElement.ClearBinding.md) | Removes a binding from the element. |
| [ClearBindings](UIElements.VisualElement.ClearBindings.md) | Removes all bindings from the element. |
| [ClearClassList](UIElements.VisualElement.ClearClassList.md) | Removes all classes from the class list of this element. AddToClassList |
| [Contains](UIElements.VisualElement.Contains.md) | Checks if this element is an ancestor of the specified child element. |
| [ContainsPoint](UIElements.VisualElement.ContainsPoint.md) | Checks if the specified point intersects with this VisualElement's layout. |
| [ElementAt](UIElements.VisualElement.ElementAt.md) | Retrieves the child element at a specific index. |
| [EnableInClassList](UIElements.VisualElement.EnableInClassList.md) | Enables or disables the class with the given name. |
| [FindAncestorUserData](UIElements.VisualElement.FindAncestorUserData.md) | Searches up the hierarchy of this VisualElement and retrieves stored userData, if any is found. |
| [FindCommonAncestor](UIElements.VisualElement.FindCommonAncestor.md) | Finds the lowest common ancestor between two VisualElements inside the VisualTree hierarchy. |
| [GetBinding](UIElements.VisualElement.GetBinding.md) | Gets the binding instance for the provided targeted property. |
| [GetBindingInfos](UIElements.VisualElement.GetBindingInfos.md) | Gets information on all the bindings of the current element. |
| [GetClasses](UIElements.VisualElement.GetClasses.md) | Retrieve the classes for this element. |
| [GetDataSourceContext](UIElements.VisualElement.GetDataSourceContext.md) | Queries the dataSource and dataSourcePath of a binding object. |
| [GetFirstAncestorOfType](UIElements.VisualElement.GetFirstAncestorOfType.md) | Walks up the hierarchy, starting from this element's parent, and returns the first VisualElement of this type |
| [GetFirstOfType](UIElements.VisualElement.GetFirstOfType.md) | Walks up the hierarchy, starting from this element, and returns the first VisualElement of this type |
| [GetHierarchicalDataSourceContext](UIElements.VisualElement.GetHierarchicalDataSourceContext.md) | Queries the dataSource and dataSourcePath inherited from the hierarchy. |
| [HasBinding](UIElements.VisualElement.HasBinding.md) | Allows to know if a target property has a binding associated to it. |
| [IndexOf](UIElements.VisualElement.IndexOf.md) | Retrieves the child index of the specified VisualElement. |
| [Insert](UIElements.VisualElement.Insert.md) | Insert an element into this element's contentContainer |
| [IsMarkedForRepaint](UIElements.VisualElement.IsMarkedForRepaint.md) | Checks if the VisualElement is marked dirty for repaint. |
| [MarkDirtyRepaint](UIElements.VisualElement.MarkDirtyRepaint.md) | Marks that the VisualElement requires a repaint. |
| [PlaceBehind](UIElements.VisualElement.PlaceBehind.md) | Places this element right before the sibling element in their parent children list. If the element and the sibling position overlap, the element will be visually behind of its sibling. |
| [PlaceInFront](UIElements.VisualElement.PlaceInFront.md) | Places this element right after the sibling element in their parent children list. If the element and the sibling position overlap, the element will be visually in front of its sibling. |
| [Remove](UIElements.VisualElement.Remove.md) | Removes this child from the hierarchy of its contentContainer. |
| [RemoveAt](UIElements.VisualElement.RemoveAt.md) | Removes a child, at the provided index, from the list of children of the current element. |
| [RemoveFromClassList](UIElements.VisualElement.RemoveFromClassList.md) | Removes a class from the class list of the element. |
| [RemoveFromHierarchy](UIElements.VisualElement.RemoveFromHierarchy.md) | Removes this element from its parent hierarchy. |
| [SendEvent](UIElements.VisualElement.SendEvent.md) | Sends an event to the event handler. |
| [SendToBack](UIElements.VisualElement.SendToBack.md) | Sends this element to the beginning of its parent children list. The element will be visually behind any overlapping sibling elements. |
| [SetActivePseudoState](UIElements.VisualElement.SetActivePseudoState.md) | Sets whether or not this element is displayed as being active. |
| [SetBinding](UIElements.VisualElement.SetBinding.md) | Assigns a binding between a target and a source. |
| [SetCheckedPseudoState](UIElements.VisualElement.SetCheckedPseudoState.md) | Sets whether or not this element is displayed as being checked. |
| [SetEnabled](UIElements.VisualElement.SetEnabled.md) | Changes the VisualElement enabled state. A disabled visual element does not receive most events. |
| [Sort](UIElements.VisualElement.Sort.md) | Reorders child elements from this VisualElement contentContainer. |
| [ToggleInClassList](UIElements.VisualElement.ToggleInClassList.md) | Toggles between adding and removing the given class name from the class list. |
| [TryGetBinding](UIElements.VisualElement.TryGetBinding.md) | Gets the binding instance for the provided targeted property. |
| [TryGetDataSourceContext](UIElements.VisualElement.TryGetDataSourceContext.md) | Queries the dataSource and dataSourcePath of a binding object. |
| [TryGetLastBindingToSourceResult](UIElements.VisualElement.TryGetLastBindingToSourceResult.md) | Returns the last BindingResult of a binding object from the UI to the data source. |
| [TryGetLastBindingToUIResult](UIElements.VisualElement.TryGetLastBindingToUIResult.md) | Returns the last BindingResult of a binding object from the data source to the UI. |

### Protected Methods

| Method | Description |
| --- | --- |
| [HandleEventBubbleUp](UIElements.CallbackEventHandler.HandleEventBubbleUp.md) | Executes logic on this element during the BubbleUp phase, immediately before this element's BubbleUp callbacks. Calling StopPropagation will prevent further invocations of this method along the propagation path. |
| [HandleEventTrickleDown](UIElements.CallbackEventHandler.HandleEventTrickleDown.md) | Executes logic on this element during the TrickleDown phase, immediately after this element's TrickleDown callbacks. Calling StopPropagation will prevent further invocations of this method along the propagation path. |
| [NotifyPropertyChanged](UIElements.CallbackEventHandler.NotifyPropertyChanged.md) | Informs the data binding system that a property of a control has changed. |
