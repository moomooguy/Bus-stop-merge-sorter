import gradio as gr
import os
from merge_sort import merge_sort_with_steps


stops = []

def sort_stops():
    if not stops:
        return [], "add at least one stop first.", ""

    ranked_stops, steps = merge_sort_with_steps(stops)

    explanation = "\n".join(steps)

    biggest_stop = ranked_stops[0]
    #since this list is sorted this directly grabs the stop with the most people
    extra = (
        f"extra shuttle is recommended for "
        f"{biggest_stop[0]} ({biggest_stop[1]} people)"
    )
    return ranked_stops, "Stops ranked.", explanation, extra
#this adds a stop, and checks if it is a valid user entry
def add_stop(name, crowd):
    
    if not name.strip():
        return stops, "enter a stop name."

    if crowd is None or not float(crowd).is_integer() or crowd < 0:
        return stops, "Crowd count must be a positive whole number."

    stops.append((name.strip(), int(crowd)))

    return stops, f"Added {name.strip()}."

#this clears the stops
def clear_stops():
    stops.clear()
    return [], "stops cleared."
#ui stuff
with gr.Blocks() as app:
    gr.Markdown("# Bus stops merge sorter")
    gr.Markdown("Enter bus stop names and their crowd counts.")

    stop_name = gr.Textbox(label="Stop Name")
    crowd_count = gr.Number(label="Crowd Count", precision=0)
    clear_button = gr.Button("clear stops")
    add_button = gr.Button("Add Stop")
    sort_button = gr.Button("Rank Stops")

    status = gr.Textbox(label="Status", interactive=False)

    stop_table = gr.Dataframe(
        headers=["Stop Name", "Crowd Count"],
        label="Bus Stop Rankings",
        interactive=False
    )

    process_output = gr.Textbox(
        label="Merge sort process",
        lines=20,
        interactive=False
    )
    recommendation_output = gr.Textbox(
        label="extra shuttle recommendation",
        interactive=False
    )

    add_button.click(
        fn=add_stop,
        inputs=[stop_name, crowd_count],
        outputs=[stop_table, status]
    )

    sort_button.click(
        fn=sort_stops,
        inputs=[],
        outputs=[stop_table, status, process_output,recommendation_output]
    )

    clear_button.click(
        fn=clear_stops,
        inputs=[],
        outputs=[stop_table, status]
    
    )


app.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
