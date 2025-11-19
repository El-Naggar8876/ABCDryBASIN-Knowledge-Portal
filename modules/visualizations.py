"""
Visualization functions for creating charts and plots
"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime

def create_time_series_plot(df, x_col='date', y_col='value', title='Time Series', 
                            y_label='Value', color='#1f77b4'):
    """
    Create an interactive time series plot using Plotly
    
    Args:
        df: pandas DataFrame
        x_col: Column name for x-axis (dates)
        y_col: Column name for y-axis (values)
        title: Plot title
        y_label: Y-axis label
        color: Line color
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df[x_col],
        y=df[y_col],
        mode='lines+markers',
        name=y_label,
        line=dict(color=color, width=2),
        marker=dict(size=4)
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title='Date',
        yaxis_title=y_label,
        hovermode='x unified',
        template='plotly_white',
        height=400
    )
    
    return fig

def create_comparison_plot(df1, df2, labels=['Scenario 1', 'Scenario 2'], 
                          title='Scenario Comparison', y_label='Value'):
    """
    Create a comparison plot for two time series
    
    Args:
        df1: First DataFrame with 'date' and 'value' columns
        df2: Second DataFrame with 'date' and 'value' columns
        labels: List of labels for the two scenarios
        title: Plot title
        y_label: Y-axis label
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df1['date'],
        y=df1['value'],
        mode='lines',
        name=labels[0],
        line=dict(color='#2E86AB', width=2)
    ))
    
    fig.add_trace(go.Scatter(
        x=df2['date'],
        y=df2['value'],
        mode='lines',
        name=labels[1],
        line=dict(color='#A23B72', width=2)
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title='Date',
        yaxis_title=y_label,
        hovermode='x unified',
        template='plotly_white',
        height=400,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig

def create_bar_chart(data_dict, title='Bar Chart', x_label='Category', y_label='Value'):
    """
    Create a bar chart from a dictionary
    
    Args:
        data_dict: Dictionary with categories as keys and values
        title: Chart title
        x_label: X-axis label
        y_label: Y-axis label
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure(data=[
        go.Bar(
            x=list(data_dict.keys()),
            y=list(data_dict.values()),
            marker_color='#2E86AB'
        )
    ])
    
    fig.update_layout(
        title=title,
        xaxis_title=x_label,
        yaxis_title=y_label,
        template='plotly_white',
        height=400
    )
    
    return fig

def create_pie_chart(data_dict, title='Distribution'):
    """
    Create a pie chart from a dictionary
    
    Args:
        data_dict: Dictionary with categories as keys and values
        title: Chart title
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure(data=[go.Pie(
        labels=list(data_dict.keys()),
        values=list(data_dict.values()),
        hole=0.3
    )])
    
    fig.update_layout(
        title=title,
        template='plotly_white',
        height=400
    )
    
    return fig

def create_vulnerability_heatmap(data, areas, indices, title='Vulnerability Heatmap'):
    """
    Create a heatmap for vulnerability indices across pilot areas
    
    Args:
        data: 2D array or DataFrame with vulnerability scores
        areas: List of pilot area names
        indices: List of index names (e.g., ['SVI', 'MSRRI'])
        title: Heatmap title
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure(data=go.Heatmap(
        z=data,
        x=indices,
        y=areas,
        colorscale='RdYlGn_r',
        text=data,
        texttemplate='%{text:.2f}',
        textfont={"size": 10},
        colorbar=dict(title="Score")
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title='Vulnerability Index',
        yaxis_title='Pilot Area',
        template='plotly_white',
        height=500
    )
    
    return fig

def create_gauge_chart(value, title='Indicator', max_value=100, 
                      thresholds=[33, 66], colors=['green', 'yellow', 'red']):
    """
    Create a gauge chart for displaying single indicator values
    
    Args:
        value: Current value
        title: Gauge title
        max_value: Maximum value on gauge
        thresholds: List of threshold values
        colors: List of colors for ranges
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={'text': title},
        gauge={
            'axis': {'range': [None, max_value]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, thresholds[0]], 'color': colors[0]},
                {'range': [thresholds[0], thresholds[1]], 'color': colors[1]},
                {'range': [thresholds[1], max_value], 'color': colors[2]}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': thresholds[1]
            }
        }
    ))
    
    fig.update_layout(
        template='plotly_white',
        height=300
    )
    
    return fig

def create_multi_line_chart(df, x_col, y_cols, title='Multi-line Chart', 
                           y_label='Value', colors=None):
    """
    Create a multi-line chart from DataFrame
    
    Args:
        df: pandas DataFrame
        x_col: Column name for x-axis
        y_cols: List of column names for y-axes
        title: Chart title
        y_label: Y-axis label
        colors: List of colors for lines
    
    Returns:
        plotly.graph_objects.Figure
    """
    if colors is None:
        colors = px.colors.qualitative.Set2
    
    fig = go.Figure()
    
    for i, col in enumerate(y_cols):
        fig.add_trace(go.Scatter(
            x=df[x_col],
            y=df[col],
            mode='lines',
            name=col,
            line=dict(color=colors[i % len(colors)], width=2)
        ))
    
    fig.update_layout(
        title=title,
        xaxis_title=x_col,
        yaxis_title=y_label,
        hovermode='x unified',
        template='plotly_white',
        height=400,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig

def create_stacked_bar_chart(df, x_col, y_cols, title='Stacked Bar Chart', 
                            y_label='Value'):
    """
    Create a stacked bar chart
    
    Args:
        df: pandas DataFrame
        x_col: Column name for x-axis (categories)
        y_cols: List of column names to stack
        title: Chart title
        y_label: Y-axis label
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure()
    
    for col in y_cols:
        fig.add_trace(go.Bar(
            x=df[x_col],
            y=df[col],
            name=col
        ))
    
    fig.update_layout(
        title=title,
        xaxis_title=x_col,
        yaxis_title=y_label,
        barmode='stack',
        template='plotly_white',
        height=400,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig

def create_scatter_plot(df, x_col, y_col, color_col=None, size_col=None,
                       title='Scatter Plot', x_label='X', y_label='Y'):
    """
    Create a scatter plot with optional color and size encoding
    
    Args:
        df: pandas DataFrame
        x_col: Column name for x-axis
        y_col: Column name for y-axis
        color_col: Optional column for color encoding
        size_col: Optional column for size encoding
        title: Plot title
        x_label: X-axis label
        y_label: Y-axis label
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = px.scatter(
        df,
        x=x_col,
        y=y_col,
        color=color_col,
        size=size_col,
        title=title,
        labels={x_col: x_label, y_col: y_label},
        template='plotly_white',
        height=400
    )
    
    return fig
