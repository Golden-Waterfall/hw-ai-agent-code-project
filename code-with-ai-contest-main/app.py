import streamlit as st
import pandas as pd
import pydeck as pdk


def load_data():
    df = pd.read_csv('data/signal_samples.csv')
    return df


def get_signal_color(rsrp):
    if rsrp >= -90:
        return [0, 255, 0, 160]
    elif rsrp <= -110:
        return [255, 0, 0, 160]
    else:
        yellow_value = int(255 * ((rsrp + 110) / 20))
        return [255, 255 - yellow_value, 0, 160]


st.set_page_config(
    page_title="5G信号可视化看板",
    page_icon="📡",
    layout="wide"
)

st.title("📡 5G信号可视化看板")

df = load_data()

st.sidebar.header("筛选器")

bands = ['全部'] + sorted(df['Band'].unique().tolist())
selected_band = st.sidebar.selectbox("频段筛选", bands)

terminal_types = ['全部'] + sorted(df['TerminalType'].unique().tolist())
selected_terminal = st.sidebar.selectbox("终端类型筛选", terminal_types)

min_rsrp, max_rsrp = int(df['RSRP_dBm'].min()), int(df['RSRP_dBm'].max())
rsrp_range = st.sidebar.slider(
    "RSRP范围 (dBm)",
    min_rsrp,
    max_rsrp,
    (min_rsrp, max_rsrp)
)

filtered_df = df.copy()
if selected_band != '全部':
    filtered_df = filtered_df[filtered_df['Band'] == selected_band]
if selected_terminal != '全部':
    filtered_df = filtered_df[filtered_df['TerminalType'] == selected_terminal]
filtered_df = filtered_df[
    (filtered_df['RSRP_dBm'] >= rsrp_range[0]) &
    (filtered_df['RSRP_dBm'] <= rsrp_range[1])
]

st.subheader(f"信号热力地图 (共 {len(filtered_df)} 个信号点)")

if not filtered_df.empty:
    filtered_df['color'] = filtered_df['RSRP_dBm'].apply(get_signal_color)

    view_state = pdk.ViewState(
        latitude=filtered_df['Latitude'].mean(),
        longitude=filtered_df['Longitude'].mean(),
        zoom=11,
        pitch=0,
        bearing=0
    )

    scatter_layer = pdk.Layer(
        "ScatterplotLayer",
        data=filtered_df,
        get_position='[Longitude, Latitude]',
        get_color='color',
        get_radius=150,
        pickable=True,
        opacity=0.8
    )

    r = pdk.Deck(
        layers=[scatter_layer],
        initial_view_state=view_state,
        map_style='mapbox://styles/mapbox/light-v9',
        tooltip={
            'html': '<b>小区ID:</b> {CellID}<br/>'
                    '<b>频段:</b> {Band}<br/>'
                    '<b>RSRP:</b> {RSRP_dBm} dBm<br/>'
                    '<b>SINR:</b> {SINR_dB} dB<br/>'
                    '<b>终端类型:</b> {TerminalType}<br/>'
                    '<b>下载速率:</b> {Download_Mbps} Mbps',
            'style': {
                'backgroundColor': 'rgba(255, 255, 255, 0.9)',
                'color': '#000000'
            }
        }
    )

    st.pydeck_chart(r, use_container_width=True)

    color_legend_col1, color_legend_col2, color_legend_col3 = st.columns([1, 1, 1])
    with color_legend_col1:
        st.markdown("🟢 **强信号**: RSRP >= -90 dBm")
    with color_legend_col2:
        st.markdown("🟡 **中信号**: -110 < RSRP < -90 dBm")
    with color_legend_col3:
        st.markdown("🔴 **弱信号**: RSRP <= -110 dBm")
else:
    st.warning("没有符合条件的数据")

col1, col2 = st.columns(2)

with col1:
    st.subheader("各频段基站数量统计")
    band_stats = filtered_df['Band'].value_counts().reset_index()
    band_stats.columns = ['频段', '数量']
    st.bar_chart(band_stats.set_index('频段'), use_container_width=True)

with col2:
    st.subheader("终端类型占比")
    terminal_stats = filtered_df['TerminalType'].value_counts().reset_index()
    terminal_stats.columns = ['终端类型', '数量']
    st.bar_chart(terminal_stats.set_index('终端类型'), use_container_width=True)

st.subheader("数据统计概览")
stats_col1, stats_col2, stats_col3, stats_col4 = st.columns(4)
with stats_col1:
    st.metric("总数据点", len(filtered_df))
with stats_col2:
    avg_rsrp = filtered_df['RSRP_dBm'].mean() if not filtered_df.empty else 0
    st.metric("平均RSRP", f"{avg_rsrp:.2f} dBm")
with stats_col3:
    avg_sinr = filtered_df['SINR_dB'].mean() if not filtered_df.empty else 0
    st.metric("平均SINR", f"{avg_sinr:.2f} dB")
with stats_col4:
    avg_download = filtered_df['Download_Mbps'].mean() if not filtered_df.empty else 0
    st.metric("平均下载速率", f"{avg_download:.2f} Mbps")
