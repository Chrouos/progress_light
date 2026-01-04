import time
from src.progresslight import Logger, ProgressBar, SingleProgress

def run_basic_styles(sp: SingleProgress, total: int) -> None:
    styles = ["dash", "block", "pipe", "dot", "chevron"]
    colors = ["blue", "green", "red"]
    for style, color in zip(styles, colors * 2):
        bar = sp.add(ProgressBar(
            description=f"Style {style}",
            total_size=total,
            item="items",
            style=style,
            color=color,
        ))
        for _ in range(total):
            time.sleep(0.01)
            bar.update(1)


def run_packages_style(sp: SingleProgress, total: int) -> None:
    bar = sp.add(ProgressBar(
        description="Preparing packages...",
        total_size=total,
        item="pyarrow",
        style="packages",
        color="blue",
        unit=" MiB",
        label_width=16,
    ))
    for _ in range(total):
        time.sleep(0.02)
        bar.update(1)


def run_iter_example(sp: SingleProgress, total: int) -> None:
    data = list(range(total))
    bar = sp.add(ProgressBar(
        description="Finalizing",
        total_size=len(data),
        item="steps",
        color="red",
    ))
    for _ in bar.iter(data):
        time.sleep(0.01)


def main() -> None:
    sp = SingleProgress(force_tty=True, keep_finished=True, single_line_only=True)
    logger = Logger(progress=sp)
    logger.info("start")

    # run_basic_styles(sp, total=40)
    # logger.info("styles done")

    run_packages_style(sp, total=30)
    logger.info("packages done")

    run_iter_example(sp, total=50)
    logger.info("iter done")

    sp.done()


if __name__ == "__main__":
    main()
