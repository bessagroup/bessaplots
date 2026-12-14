"""Font sizes of the dissertation style: 10 pt primary, 9 pt secondary text."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import pytest  # noqa: E402

import bessaplots  # noqa: E402, F401  (registers the styles)


@pytest.fixture
def fig_ax():
    with plt.style.context("dissertation"):
        fig, ax = plt.subplots()
        yield fig, ax
    plt.close(fig)


def test_annotations_are_9pt(fig_ax):
    _, ax = fig_ax
    assert ax.text(0.5, 0.5, "note").get_fontsize() == 9
    assert ax.annotate("arrow", xy=(0.2, 0.2)).get_fontsize() == 9


def test_axis_labels_and_titles_are_10pt(fig_ax):
    fig, ax = fig_ax
    assert ax.set_xlabel("x").get_fontsize() == 10
    assert ax.set_ylabel("y").get_fontsize() == 10
    assert ax.set_title("title").get_fontsize() == 10
    assert fig.suptitle("figure title").get_fontsize() == 10
    assert fig.supxlabel("figure x").get_fontsize() == 10
    assert fig.supylabel("figure y").get_fontsize() == 10


def test_ticks_and_legend_are_9pt(fig_ax):
    _, ax = fig_ax
    ax.plot([0, 1], [0, 1], label="line")
    legend = ax.legend(title="legend title")
    assert legend.get_texts()[0].get_fontsize() == 9
    assert legend.get_title().get_fontsize() == 9
    for axis in (ax.xaxis, ax.yaxis):
        tick = axis.get_major_ticks()[0]
        assert tick.label1.get_fontsize() == 9
