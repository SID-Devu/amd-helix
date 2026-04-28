from flask import Flask, render_template, jsonify
from data import (
    GPU_CATALOG, CLUSTER_CONFIGS, AI_MODELS, BENCHMARKS,
    REVENUE_STREAMS, TOTAL_PROJECTIONS, ENTERPRISE_CUSTOMERS,
    PLATFORM_STATS, LIVE_DEPLOYMENTS, REVENUE_HISTORY,
    GPU_UTILIZATION_TIMELINE, KEY_MILESTONES,
)

app = Flask(__name__)


@app.context_processor
def inject_globals():
    return {"stats": PLATFORM_STATS}


@app.route("/")
def dashboard():
    return render_template(
        "dashboard.html",
        stats=PLATFORM_STATS,
        gpus=GPU_CATALOG,
        deployments=LIVE_DEPLOYMENTS,
        customers=ENTERPRISE_CUSTOMERS[:6],
        milestones=KEY_MILESTONES[-5:],
    )


@app.route("/models")
def models():
    category = None
    filtered = AI_MODELS
    return render_template("models.html", models=filtered, category=category)


@app.route("/compute")
def compute():
    return render_template("compute.html", gpus=GPU_CATALOG, clusters=CLUSTER_CONFIGS)


@app.route("/benchmarks")
def benchmarks():
    return render_template("benchmarks.html", benchmarks=BENCHMARKS, gpus=GPU_CATALOG)


@app.route("/deploy")
def deploy():
    return render_template("deploy.html", deployments=LIVE_DEPLOYMENTS, models=AI_MODELS, clusters=CLUSTER_CONFIGS)


@app.route("/revenue")
def revenue():
    return render_template(
        "revenue.html",
        streams=REVENUE_STREAMS,
        projections=TOTAL_PROJECTIONS,
        customers=ENTERPRISE_CUSTOMERS,
        milestones=KEY_MILESTONES,
    )


@app.route("/api/gpus")
def api_gpus():
    return jsonify(GPU_CATALOG)


@app.route("/api/models")
def api_models():
    return jsonify(AI_MODELS)


@app.route("/api/benchmarks")
def api_benchmarks():
    return jsonify(BENCHMARKS)


@app.route("/api/revenue-history")
def api_revenue_history():
    return jsonify(REVENUE_HISTORY)


@app.route("/api/utilization")
def api_utilization():
    return jsonify(GPU_UTILIZATION_TIMELINE)


@app.route("/api/projections")
def api_projections():
    return jsonify(TOTAL_PROJECTIONS)


@app.route("/api/stats")
def api_stats():
    return jsonify(PLATFORM_STATS)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5001)
