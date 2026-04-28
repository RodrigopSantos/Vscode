import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def create_control_chart(df: pd.DataFrame) -> go.Figure:
    """Create a control chart for monthly exam counts.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame with columns 'meses' (YYYY-MM) and 'n_exames'.
    """
    df = df.copy()
    df['meses'] = pd.to_datetime(df['meses'], format="%Y-%m")
    df_filtrado = df[df['meses'] >= '2023-01-01'].copy()

    media = df_filtrado['n_exames'].mean()
    dp = df_filtrado['n_exames'].std()
    ucl = media + 3 * dp
    lcl = media - 3 * dp

    df_filtrado['is_marco'] = df_filtrado['meses'].dt.month == 8
    df_filtrado['out_of_control'] = (
        (df_filtrado['n_exames'] > ucl) | (df_filtrado['n_exames'] < lcl)
    )

    fig = px.line(
        df_filtrado,
        x='meses',
        y='n_exames',
        title='Número Total de Exames',
        line_shape='linear'
    )
    fig.update_traces(line=dict(color='green'))

    fig.add_scatter(
        x=df_filtrado.loc[df_filtrado['is_marco'], 'meses'],
        y=df_filtrado.loc[df_filtrado['is_marco'], 'n_exames'],
        mode='markers',
        marker=dict(color='red', size=10),
        name='Maio',
        showlegend=False,
    )

    fig.add_scatter(
        x=df_filtrado.loc[df_filtrado['out_of_control'], 'meses'],
        y=df_filtrado.loc[df_filtrado['out_of_control'], 'n_exames'],
        mode='markers',
        marker=dict(color='orange', size=10),
        name='Fora de controle',
    )

    fig.add_hline(
        y=media,
        line_dash="dot",
        line_color="blue",
        line_width=2,
        annotation_text=f'Média={media:.0f}',
        annotation_position="bottom left",
    )
    fig.add_hline(
        y=ucl,
        line_dash="dash",
        line_color="red",
        line_width=2,
        annotation_text=f'UCL={ucl:.0f}',
        annotation_position="top left",
    )
    fig.add_hline(
        y=lcl,
        line_dash="dash",
        line_color="red",
        line_width=2,
        annotation_text=f'LCL={lcl:.0f}',
        annotation_position="bottom left",
    )
    fig.update_layout(yaxis_title='Número total de exames', xaxis_title='Tempo')
    return fig


if __name__ == "__main__":
    import numpy as np

    rng = pd.date_range('2023-01-01', periods=24, freq='M').strftime('%Y-%m')
    values = np.random.randint(100000, 300000, size=len(rng))
    df = pd.DataFrame({'meses': rng, 'n_exames': values})
    fig = create_control_chart(df)
    fig.show()
