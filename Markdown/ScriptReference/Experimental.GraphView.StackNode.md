---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.StackNode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.StackNode.html"
source_sha256: 14087a2715e188ddb53abc8f90560b20c75d0fdb752298bbc83da39fc9613a7f
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# StackNode

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[Experimental.GraphView.Node](Experimental.GraphView.Node.md)

  

Implements interfaces:[IDropTarget](Experimental.GraphView.IDropTarget.md)

## Declaration

```csharp

```

### Description

Use this class to customize StackNodes and to manage dragging GraphElements over StackNodes.

### Properties

| Property | Description |
| --- | --- |
| [contentContainer](Experimental.GraphView.StackNode-contentContainer.md) | The content container of this StackNode. |
| [dragEntered](Experimental.GraphView.StackNode-dragEntered.md) | Indicates if items from this stack are currently being dragged. |
| [dropPreviewTemplate](Experimental.GraphView.StackNode-dropPreviewTemplate.md) | Use this property to customize the preview that appears when GraphElements are dragged over the StackNode. |
| [hasMultipleSelectionSupport](Experimental.GraphView.StackNode-hasMultipleSelectionSupport.md) | Returns true if the StackNode supports multiselection. |
| [headerContainer](Experimental.GraphView.StackNode-headerContainer.md) | Use this property to customize the header for this StackNode. |

### Constructors

| Constructor | Description |
| --- | --- |
| [StackNode](Experimental.GraphView.StackNode-ctor.md) | StackNode constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddElement](Experimental.GraphView.StackNode.AddElement.md) | Adds the specified GraphElement to the StackNode. |
| [CanAcceptDrop](Experimental.GraphView.StackNode.CanAcceptDrop.md) | Indicates whether this StackNode accepts the current drop event. |
| [CollectElements](Experimental.GraphView.StackNode.CollectElements.md) | Retrieves the set of nodes contained in this stack and its edges. The retrieved graph elements match a specific condition. |
| [DragEnter](Experimental.GraphView.StackNode.DragEnter.md) | This method is automatically called when a drag leave event occurs. |
| [DragExited](Experimental.GraphView.StackNode.DragExited.md) | This method is automatically called when a drag exit event occurs. |
| [DragLeave](Experimental.GraphView.StackNode.DragLeave.md) | This method is automatically called when a drag leave event occurs. |
| [DragPerform](Experimental.GraphView.StackNode.DragPerform.md) | This method is automatically called when a drop event occurs. |
| [DragUpdated](Experimental.GraphView.StackNode.DragUpdated.md) | This method is automatically called when a drag updated event occurs. |
| [GetInsertionIndex](Experimental.GraphView.StackNode.GetInsertionIndex.md) | Retrieves the insertion index in the StackNode if an item is dropped at the specified world position. |
| [InsertElement](Experimental.GraphView.StackNode.InsertElement.md) | Inserts the specified GraphElement at the specified index in this StackNode. |
| [OnStartDragging](Experimental.GraphView.StackNode.OnStartDragging.md) | This method is automatically called when an element of the stack is about to be dragged out of it. |
| [RemoveElement](Experimental.GraphView.StackNode.RemoveElement.md) | Removes the specified GraphElement from this StackNode. |

### Protected Methods

| Method | Description |
| --- | --- |
| [AcceptsElement](Experimental.GraphView.StackNode.AcceptsElement.md) | Checks whether the specified GraphElement can be added to this StackNode. |
| [OnCustomStyleResolved](Experimental.GraphView.StackNode.OnCustomStyleResolved.md) | Called when the custom style properties are resolved. |
| [OnSeparatorContextualMenuEvent](Experimental.GraphView.StackNode.OnSeparatorContextualMenuEvent.md) | This method is automatically called when a contextual menu is about to appear on a StackNode separator. |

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
| [capabilities](Experimental.GraphView.GraphElement-capabilities.md) | The GraphElement's capabilities. |
| [elementTypeColor](Experimental.GraphView.GraphElement-elementTypeColor.md) | The color used for the MiniMap view. |
| [layer](Experimental.GraphView.GraphElement-layer.md) | The GraphElement's layer in the graph. |
| [selected](Experimental.GraphView.GraphElement-selected.md) | True if the GraphElement is currently selected. |
| [showInMiniMap](Experimental.GraphView.GraphElement-showInMiniMap.md) | Whether the element is shown in the minimap. |
| [title](Experimental.GraphView.GraphElement-title.md) | The GraphElement's title. |
| [expanded](Experimental.GraphView.Node-expanded.md) | Is node expanded. |
| [extensionContainer](Experimental.GraphView.Node-extensionContainer.md) | Empty container used to display custom elements. After adding elements, call RefreshExpandedState in order to toggle this container visibility. |
| [inputContainer](Experimental.GraphView.Node-inputContainer.md) | Input container used for input ports. |
| [mainContainer](Experimental.GraphView.Node-mainContainer.md) | Main container that includes all other containers. |
| [outputContainer](Experimental.GraphView.Node-outputContainer.md) | Outputs container, used for output ports. |
| [title](Experimental.GraphView.Node-title.md) | Node's title element. |
| [titleButtonContainer](Experimental.GraphView.Node-titleButtonContainer.md) | Title bar button container. Contains the top right buttons. |
| [titleContainer](Experimental.GraphView.Node-titleContainer.md) | Title bar container. |
| [topContainer](Experimental.GraphView.Node-topContainer.md) | Entire top area containing input and output containers. |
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
| [GetGlobalCenter](Experimental.GraphView.GraphElement.GetGlobalCenter.md) | Get the GraphElement's center point. |
| [GetPosition](Experimental.GraphView.GraphElement.GetPosition.md) | Get the GraphElement position. |
| [HitTest](Experimental.GraphView.GraphElement.HitTest.md) | See if point is over the GraphElement. |
| [IsAscendable](Experimental.GraphView.GraphElement.IsAscendable.md) | Checks if the GraphElement is automatically brought to front when selected. |
| [IsCopiable](Experimental.GraphView.GraphElement.IsCopiable.md) | Checks whether the GraphElement is copiable. |
| [IsDroppable](Experimental.GraphView.GraphElement.IsDroppable.md) | The GraphElement is drag&droppable. |
| [IsGroupable](Experimental.GraphView.GraphElement.IsGroupable.md) | Checks whether the GraphElement is groupable. |
| [IsMovable](Experimental.GraphView.GraphElement.IsMovable.md) | The GraphElement is movable. |
| [IsRenamable](Experimental.GraphView.GraphElement.IsRenamable.md) | The GraphElement is renamable. |
| [IsResizable](Experimental.GraphView.GraphElement.IsResizable.md) | The GraphElement is resizable. |
| [IsSelectable](Experimental.GraphView.GraphElement.IsSelectable.md) | The GraphElement is selectable. |
| [IsSelected](Experimental.GraphView.GraphElement.IsSelected.md) | The GraphElement is currently selected in specific container. |
| [IsSnappable](Experimental.GraphView.GraphElement.IsSnappable.md) | Checks whether the GraphElement is snappable. |
| [IsStackable](Experimental.GraphView.GraphElement.IsStackable.md) | Checks whether the GraphElement is stackable. |
| [OnSelected](Experimental.GraphView.GraphElement.OnSelected.md) | Called when the GraphElement is selected. |
| [OnUnselected](Experimental.GraphView.GraphElement.OnUnselected.md) | Called when the GraphElement is unselected. |
| [ResetLayer](Experimental.GraphView.GraphElement.ResetLayer.md) | Reset the GraphElement to its original layer. |
| [Select](Experimental.GraphView.GraphElement.Select.md) | Select the GraphElement. |
| [SetPosition](Experimental.GraphView.GraphElement.SetPosition.md) | Set the GraphElement position. |
| [Unselect](Experimental.GraphView.GraphElement.Unselect.md) | Deselect the GraphElement. |
| [BuildContextualMenu](Experimental.GraphView.Node.BuildContextualMenu.md) | Add menu items to the node contextual menu. |
| [InstantiatePort](Experimental.GraphView.Node.InstantiatePort.md) | Create a new port specific to this node. |
| [RefreshExpandedState](Experimental.GraphView.Node.RefreshExpandedState.md) | After adding custom elements to the extensionContainer, call this method in order for them to become visible. |
| [RefreshPorts](Experimental.GraphView.Node.RefreshPorts.md) | Refresh the layout of the ports. |
| [SetPosition](Experimental.GraphView.Node.SetPosition.md) | Set node position. |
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
| [OnPortRemoved](Experimental.GraphView.Node.OnPortRemoved.md) | Called when port is remove. |
| [ToggleCollapse](Experimental.GraphView.Node.ToggleCollapse.md) | Toggle node's collapse state. |
| [UseDefaultStyling](Experimental.GraphView.Node.UseDefaultStyling.md) | Applies the default styling of Node. This must be explicitly called by Node subclasses that use their own uxml files. |
